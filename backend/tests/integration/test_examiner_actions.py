"""Examiner decisions go to the hash-chained audit log, not browser memory."""
import pytest
from fastapi.testclient import TestClient

import ulpin3d.api.main as api
from ulpin3d.identity.registry import RegistryStore


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(api, "_REGISTRY_STORE", RegistryStore(db_path=str(tmp_path / "reg.db")))
    return TestClient(api.app)


def test_record_and_list_actions(client):
    r = client.post("/api/examiner/actions", json={
        "building_id": "BLR-BLD-00001", "action": "ACCEPT", "examiner": "A. Rao",
        "finding_id": "BLR-BLD-00001:CHK_PARCEL_CONTAIN", "tier": "T2", "note": "Parcel confirmed on site"})
    assert r.status_code == 201
    body = r.json()
    assert body["action"] == "EXAMINER_ACCEPT" and body["actor"] == "A. Rao" and len(body["this_hash"]) == 64
    client.post("/api/examiner/actions", json={"building_id": "BLR-BLD-00001", "action": "REJECT",
                                               "examiner": "A. Rao"})
    listed = client.get("/api/examiner/actions", params={"building_id": "BLR-BLD-00001"}).json()
    assert [e["action"] for e in listed] == ["EXAMINER_REJECT", "EXAMINER_ACCEPT"]
    assert listed[1]["payload"] == {"note": "Parcel confirmed on site", "tier": "T2"}
    assert client.get("/audit/verify").json()["valid"]


def test_override_needs_justification(client):
    r = client.post("/api/examiner/actions", json={"building_id": "B", "action": "OVERRIDE",
                                                   "examiner": "A. Rao", "note": "ok"})
    assert r.status_code == 422
    r = client.post("/api/examiner/actions", json={"building_id": "B", "action": "OVERRIDE",
                                                   "examiner": "A. Rao",
                                                   "note": "Sanctioned plan amendment 2026/114 covers it"})
    assert r.status_code == 201


def test_rejects_unknown_actions_and_anonymous(client):
    assert client.post("/api/examiner/actions", json={"building_id": "B", "action": "DELETE",
                                                      "examiner": "A. Rao"}).status_code == 422
    assert client.post("/api/examiner/actions", json={"building_id": "B", "action": "ACCEPT",
                                                      "examiner": ""}).status_code == 422


def finding(k, status, **more):
    return {"finding_id": f"F{k}", "tier": "T3", "predicate": "T3_STOREY_HEIGHT", "status": status, "magnitude": 0.3, "limit": 0.15, "sigma": 0.05} | more


def test_findings_are_sorted_by_severity_until_there_are_enough_decisions(client):
    asked = [finding(1, "UNVERIFIABLE"), finding(2, "PASS"), finding(3, "WARN"), finding(4, "FAIL", magnitude=0.2), finding(5, "FAIL", magnitude=0.9)]
    answer = client.post("/api/findings/order", json={"findings": asked}).json()
    assert answer == {"finding_ids": ["F5", "F4", "F3", "F1"], "learned": False, "decisions": 0, "decisions_needed": 200}


def decide(client, k, action, **more):
    f = finding(k, **more)
    f.pop("finding_id")
    r = client.post("/api/examiner/actions", json={"building_id": f"B{k}", "action": action, "examiner": "A. Rao", "finding_id": f"F{k}", "facts": f})
    assert r.status_code == 201


def test_the_order_is_learned_from_the_log(client):
    """Here examiners confirm what was measured in T2 and reject what was measured in T3, although T3 is more severe."""
    for k in range(100):
        decide(client, k, "REJECT", status="FAIL")
        decide(client, 100 + k, "ACCEPT", status="WARN", tier="T2", predicate="T2_NO_OVERLAP")
    decide(client, 0, "ACCEPT", status="FAIL")               # a second decision replaces the first
    decide(client, 0, "REJECT", status="FAIL")
    asked = {"findings": [finding("a", "FAIL"), finding("b", "WARN", tier="T2", predicate="T2_NO_OVERLAP")]}
    answer = client.post("/api/findings/order", json=asked).json()
    assert answer["learned"] and answer["decisions"] == 200 and answer["finding_ids"] == ["Fb", "Fa"]
    assert client.get("/audit/verify").json()["valid"]


def test_an_override_or_a_decision_without_facts_teaches_nothing(client):
    client.post("/api/examiner/actions", json={"building_id": "B", "action": "ACCEPT", "examiner": "A. Rao", "finding_id": "F1"})
    client.post("/api/examiner/actions", json={"building_id": "B", "action": "OVERRIDE", "examiner": "A. Rao", "finding_id": "F2",
                                               "note": "Sanctioned plan amendment 2026/114 covers it", "facts": {"tier": "T3", "status": "FAIL"}})
    assert client.post("/api/findings/order", json={"findings": [finding(1, "FAIL")]}).json()["decisions"] == 0


def test_the_facts_of_the_server_count_more_than_those_of_the_client(client):
    from ulpin3d.validation.explain import create_finding
    f = create_finding("T2", "T2_NO_OVERLAP", "FAIL", "A", "B", 1.5)
    api._FINDINGS_CACHE[f.finding_id] = f
    r = client.post("/api/examiner/actions", json={"building_id": "B", "action": "ACCEPT", "examiner": "A. Rao", "finding_id": f.finding_id,
                                                   "facts": {"tier": "T0", "status": "PASS"}}).json()
    assert (r["payload"]["facts"]["tier"], r["payload"]["facts"]["status"], r["payload"]["facts"]["magnitude"]) == ("T2", "FAIL", 1.5)
