"""
Comprehensive Unit & Integration Tests for Phase 12 Architectural Weight Improvements
Conforms to docs/archive/implementation_plan.md Phase 12 (12A, 12B, 12C, 12D, 12E).
"""
import pytest
from fastapi.testclient import TestClient
import trimesh

from ulpin3d.api.main import app
from ulpin3d.rights.statutes import get_statutory_anchor
from ulpin3d.identity.registry import RegistryStore


import os
import tempfile
import ulpin3d.api.main as api_main
from ulpin3d.rights.rrr_model import RRRStore


@pytest.fixture
def client():
    tmp_base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".tmp"))
    os.makedirs(tmp_base, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=tmp_base) as tmpdir:
        reg_db = os.path.join(tmpdir, "test_phase12_reg.db")
        rrr_db = os.path.join(tmpdir, "test_phase12_rrr.db")

        # Point singletons to temporary DBs
        api_main._REGISTRY_STORE = RegistryStore(db_path=reg_db)
        api_main._RRR_STORE = RRRStore(db_path=rrr_db)
        api_main._ALLOCATOR = None  # Reset allocator to re-bind

        c = TestClient(app)
        yield c

        # Cleanup singletons
        api_main._REGISTRY_STORE = None
        api_main._RRR_STORE = None
        api_main._ALLOCATOR = None


def test_12a_statutory_anchor_mapping():
    """Verify statutory anchors for all classes across jurisdictions."""
    # MH Class U
    anchor_mh_u = get_statutory_anchor(cls="U", jurisdiction="IN_MH")
    assert "Maharashtra Apartment Ownership Act" in anchor_mh_u.act_name
    assert anchor_mh_u.statutory_basis == "ENACTED"

    # KA Class U
    anchor_ka_u = get_statutory_anchor(cls="U", jurisdiction="IN_KA")
    assert "Act 45 of 2026" in anchor_ka_u.act_name       # the Act of 1972 was repealed on 5 December 2026
    assert anchor_ka_u.statutory_basis == "ENACTED"
    assert anchor_ka_u.source.startswith("https://")

    # Metro E
    anchor_e = get_statutory_anchor(cls="E", jurisdiction="IN_MH")
    assert "Metro Railways" in anchor_e.act_name
    assert anchor_e.statutory_basis == "ASSUMED"

    # Subterranean T
    anchor_t = get_statutory_anchor(cls="T", jurisdiction="IN_MH")
    assert "Metro Railways" in anchor_t.act_name
    assert anchor_t.statutory_basis == "ASSUMED"          # no Act was found that gives a tunnel its own title

    # Airspace A
    anchor_a = get_statutory_anchor(cls="A", jurisdiction="IN_MH")
    assert "Vayuyan" in anchor_a.act_name                 # replaced the Aircraft Act 1934 on 1 January 2025
    assert anchor_a.statutory_basis == "ASSUMED"

    # Sandbox
    anchor_sandbox = get_statutory_anchor(cls="U", jurisdiction="SANDBOX")
    assert anchor_sandbox.statutory_basis == "SANDBOX"

    # An unknown place must not inherit the law of another one
    assert get_statutory_anchor(cls="U", jurisdiction="FR").statutory_basis == "ASSUMED"


def test_12a_resolve_endpoint_statutory_anchor(client):
    """12A.3: Resolve a class-U RID and assert statutory anchor response."""
    box = trimesh.creation.box(extents=(10.0, 8.0, 3.0))
    alloc_payload = {
        "parent_ulpin": "27123456789012",
        "building_seq": "B0001",
        "cls": "U",
        "geometry": {
            "type": "Solid",
            "vertices": box.vertices.tolist(),
            "faces": box.faces.tolist()
        },
        "jurisdiction": "IN_MH",
        "data_provenance": "REAL"
    }
    alloc_resp = client.post("/allocate", json=alloc_payload)
    assert alloc_resp.status_code == 201
    rid = alloc_resp.json()["rid"]

    resolve_resp = client.get(f"/resolve/{rid}")
    assert resolve_resp.status_code == 200
    data = resolve_resp.json()
    assert data["rid"] == rid
    assert data["jurisdiction"] == "IN_MH"
    assert data["statutory_anchor"] is not None
    assert "Apartment Ownership Act" in data["statutory_anchor"]["act_name"]
    assert data["statutory_anchor"]["statutory_basis"] == "ENACTED"


def test_12b_legacy_identifier_crosswalk(client):
    """12B.5: Allocate RID with legacy CTS, then resolve via legacy parameters."""
    box = trimesh.creation.box(extents=(12.0, 10.0, 3.0))
    alloc_payload = {
        "parent_ulpin": "27987654321098",
        "building_seq": "B0002",
        "cls": "U",
        "geometry": {
            "type": "Solid",
            "vertices": box.vertices.tolist(),
            "faces": box.faces.tolist()
        },
        "jurisdiction": "IN_MH",
        "legacy_system": "CTS",
        "legacy_value": "Plot 412/1A",
        "data_provenance": "REAL"
    }
    alloc_resp = client.post("/allocate", json=alloc_payload)
    assert alloc_resp.status_code == 201
    assigned_rid = alloc_resp.json()["rid"]

    # Resolve using standard RID
    res_direct = client.get(f"/resolve/{assigned_rid}")
    assert res_direct.status_code == 200
    legacy_ids = res_direct.json()["legacy_ids"]
    assert len(legacy_ids) == 1
    assert legacy_ids[0]["id_system"] == "CTS"
    assert legacy_ids[0]["legacy_value"] == "Plot 412/1A"

    # Resolve crosswalk via query params
    res_crosswalk = client.get("/resolve/ANY_PLACEHOLDER?legacy_system=CTS&legacy_value=Plot+412%2F1A")
    assert res_crosswalk.status_code == 200
    assert res_crosswalk.json()["rid"] == assigned_rid


def test_12c_cover_geojson_3d(client):
    """12C.4: Test GET /cover with format=geojson_3d returns valid 3D properties."""
    # Allocate two volumes: Unit (U) and Elevated Corridor (E)
    box_u = trimesh.creation.box(extents=(5.0, 5.0, 3.0))
    box_u.apply_translation([0.0, 0.0, 10.0])

    client.post("/allocate", json={
        "parent_ulpin": "27000000000001",
        "building_seq": "B0003",
        "cls": "U",
        "geometry": {
            "type": "Solid",
            "vertices": box_u.vertices.tolist(),
            "faces": box_u.faces.tolist()
        },
        "geo_anchor": [72.825, 18.925, 0.0],
        "jurisdiction": "IN_MH"
    })

    box_e = trimesh.creation.box(extents=(4.0, 4.0, 4.0))
    box_e.apply_translation([0.0, 0.0, 25.0])
    client.post("/allocate", json={
        "parent_ulpin": "27000000000001",
        "building_seq": "B0003",
        "cls": "E",
        "geometry": {
            "type": "Solid",
            "vertices": box_e.vertices.tolist(),
            "faces": box_e.faces.tolist()
        },
        "geo_anchor": [72.826, 18.926, 0.0],
        "jurisdiction": "IN_MH"
    })

    # Query cover in geojson_3d format
    cover_resp = client.get("/cover?bbox=72.80,18.90,0,72.85,18.95,100&format=geojson_3d")
    assert cover_resp.status_code == 200
    fc = cover_resp.json()
    assert fc["type"] == "FeatureCollection"
    assert len(fc["features"]) >= 2

    # Check properties of 3D features
    classes_found = set()
    for feat in fc["features"]:
        assert feat["type"] == "Feature"
        props = feat["properties"]
        classes_found.add(props["cls"])
        assert props["extrudedHeight"] > props["height"]
        assert props["fill_color"].startswith("#")
        assert "coordinates" in feat["geometry"]
        assert feat["geometry"]["type"] == "Polygon"

    assert "U" in classes_found
    assert "E" in classes_found


@pytest.mark.parametrize("depth, change, status", [(8.7, 2.5, "PASS"), (8.9, 4.5, "FAIL")])
def test_12d_rera_carpet_area_deviation(client, depth, change, status):
    """The contract limit is 3%. 87.0 m² instead of 84.5 is 2.96%, 89.0 m² is 5.3%."""
    box = trimesh.creation.box(extents=(10.0, depth, 3.0))
    rid = client.post("/allocate", json={
        "parent_ulpin": "27555555555555", "building_seq": "B0004", "cls": "U", "jurisdiction": "IN_MH",
        "geometry": {"type": "Solid", "vertices": box.vertices.tolist(), "faces": box.faces.tolist()},
        "sanctioned_carpet_area_sqm": 84.5}).json()["rid"]
    findings = client.get(f"/validate/{rid}?tiers=T4").json()["tier_results"][0]["findings"]
    area = next(f for f in findings if f["predicate"] == "T4_CARPET_AREA")
    assert area["status"] == status
    assert area["magnitude"] == pytest.approx(change, abs=0.01) and area["limit"] == pytest.approx(0.03 * 84.5)


def test_12e_sandbox_arasaka_fictional_model(client):
    """12E.5: Allocate Arasaka Tower in SANDBOX jurisdiction, asserting state law bypass."""
    # Cyberpunk mega-structure box
    box = trimesh.creation.box(extents=(50.0, 50.0, 200.0))
    alloc_resp = client.post("/allocate", json={
        "parent_ulpin": "00000000000000",
        "building_seq": "B9999",
        "cls": "U",
        "geometry": {
            "type": "Solid",
            "vertices": box.vertices.tolist(),
            "faces": box.faces.tolist()
        },
        "jurisdiction": "SANDBOX",
        "data_provenance": "SYNTHETIC",
        "sanctioned_carpet_area_sqm": 1500.0
    })
    assert alloc_resp.status_code == 201
    rid = alloc_resp.json()["rid"]

    # 1. Resolve check
    resolve_resp = client.get(f"/resolve/{rid}")
    assert resolve_resp.status_code == 200
    res_data = resolve_resp.json()
    assert res_data["jurisdiction"] == "SANDBOX"
    assert res_data["statutory_anchor"]["statutory_basis"] == "SANDBOX"

    # 2. No Indian law is applied to an invented model
    t4 = client.get(f"/validate/{rid}?tiers=T4").json()["tier_results"][0]
    assert [(f["predicate"], f["status"]) for f in t4["findings"]] == [("T4_LEGAL_BASIS", "PASS")]
