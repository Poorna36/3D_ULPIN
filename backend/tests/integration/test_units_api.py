"""From the rooms of a plan to registered flats: a model proposes, a person approves, the registry remembers who."""
import json
import pathlib
import re

import pytest
from fastapi.testclient import TestClient

import ulpin3d.api.main as api
from ulpin3d.identity.registry import RegistryStore

EXAMPLES = (pathlib.Path(__file__).resolve().parents[3] / "frontend/src/data/exampleStoreys.js").read_text(encoding="utf-8")


def example(name):
    """The storey that the site shows."""
    text = re.search(rf"export const {name} = (\{{.*?\n\}});", EXAMPLES, re.S).group(1)
    text = re.sub(r"^(  )(rooms|doors):", r'\1"\2":', text, flags=re.M)
    return json.loads(re.sub(r",(\s*[\]}])", r"\1", text))


def ask(storey, labels=True, doors=True):
    rooms = [{"room_id": r["room_id"], "polygon": r["polygon"], **({"label": r["label"]} if labels else {})} for r in storey["rooms"]]
    return {"rooms": rooms, **({"doors": storey["doors"]} if doors else {})}


def true_flats(storey):
    flats = {}
    for r in storey["rooms"]:
        flats.setdefault(r["flat"], set()).add(r["room_id"])
    return [rooms for flat, rooms in flats.items() if flat]


@pytest.fixture
def client(tmp_path):
    before = api._REGISTRY_STORE, api._ALLOCATOR
    api._REGISTRY_STORE, api._ALLOCATOR = RegistryStore(str(tmp_path / "r.db")), None
    yield TestClient(api.app)
    api._REGISTRY_STORE, api._ALLOCATOR = before


@pytest.mark.parametrize("labels", [True, False])
@pytest.mark.parametrize("doors", [True, False])
@pytest.mark.parametrize("name, at_least", [("INVENTED", 2), ("REAL", 2)])
def test_the_examples_on_the_site(client, name, at_least, labels, doors):
    """The invented storey is solved for every kind of plan. In the real one the model may miss one of three flats, but then a wrong proposal has
    to look less sure than every right one."""
    storey = example(name)
    r = client.post("/units/propose", json=ask(storey, labels, doors)).json()
    assert r["needs_approval"] and {u["proposed_by"] for u in r["units"]} == {"model"}
    flats = [u for u in r["units"] if u["kind"] == "U"]
    right = [u["confidence"] for u in flats if set(u["rooms"]) in true_flats(storey)]
    wrong = [u["confidence"] for u in flats if set(u["rooms"]) not in true_flats(storey)]
    assert len(right) >= at_least and max(wrong, default=0.0) < min(right)


def test_a_door_that_a_file_lists_twice_changes_nothing(client):
    """The Swiss training data repeats most entrance doors. A first network had learned to read them from that and failed on every normal plan."""
    storey = example("INVENTED")
    once = client.post("/units/propose", json=ask(storey)).json()
    twice = client.post("/units/propose", json=ask(storey) | {"doors": storey["doors"] + storey["doors"][5:6] * 3}).json()
    assert once == twice


def test_a_proposal_needs_a_person_and_the_name_is_kept(client):
    unit = client.post("/units/propose", json=ask(example("INVENTED"))).json()["units"][0]
    body = {"parent_ulpin": "SYNTHETIC0001A", "building_seq": "B0001", "cls": unit["kind"], "geometry": unit["geometry"], "proposed_by": unit["proposed_by"]}
    for nobody in ({}, {"approved_by": "  "}):
        r = client.post("/allocate", json=body | nobody)
        assert r.status_code == 422 and "person has to approve" in r.json()["detail"]
    assert client.get("/audit/verify").json()["entries"] == 0                      # nothing was written
    rid = client.post("/allocate", json=body | {"approved_by": "A. Examiner"}).json()["rid"]
    assert client.get(f"/lineage/{rid}").json()["versions"][0]["sign_off"]["examiner_id"] == "A. Examiner"
    entry = api._REGISTRY_STORE.list_audit_entries(rid)[0]["payload"]
    assert (entry["proposed_by"], entry["approved_by"]) == ("model", "A. Examiner")


def test_a_plan_that_names_its_flats_needs_no_model(client):
    storey = example("INVENTED")
    body = ask(storey)
    for room, true in zip(body["rooms"], storey["rooms"]):
        room["assigned_unit"] = f"Flat {true['flat']}" if true["flat"] else "Common"
    r = client.post("/units/propose", json=body).json()
    assert not r["needs_approval"] and {(u["proposed_by"], u["confidence"]) for u in r["units"]} == {("plan", None)}


def test_rooms_that_make_no_sense_are_refused(client):
    square = [[0, 0], [4, 0], [4, 4], [0, 4]]
    for rooms in ([{"room_id": "a", "polygon": [[0, 0], [4, 4], [4, 0], [0, 4]]}], [{"room_id": "a", "polygon": square}, {"room_id": "a", "polygon": square}], []):
        assert client.post("/units/propose", json={"rooms": rooms}).status_code == 422
