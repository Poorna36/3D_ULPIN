"""Public IDs: a name for an object that can be printed, posted and read out without telling where it is."""
import sqlite3

import pytest
import trimesh
from fastapi.testclient import TestClient

import ulpin3d.api.main as api
from ulpin3d.identity.allocator import ULPIN3DAllocator
from ulpin3d.identity.grammar import CROCKFORD_BASE32, is_public_id, new_public_id
from ulpin3d.identity.registry import RegistryStore

FLAT = trimesh.creation.box(extents=[10.0, 8.0, 3.0])
ANCHOR = [72.825, 18.9925, 8.5]


def test_every_wrong_character_is_noticed():
    good = new_public_id("MH")
    assert is_public_id(good) and good.startswith("MH-")
    for i in range(3, 13):
        for other in set(CROCKFORD_BASE32) - {good[i]}:
            assert not is_public_id(good[:i] + other + good[i + 1:])
    assert not is_public_id("MH2700010001AA-B0001-U00001-2") and not is_public_id("")


def test_ids_are_random_and_never_repeat():
    ids = {new_public_id("KA") for _ in range(20_000)}
    assert len(ids) == 20_000
    assert {len({i[3 + k] for i in ids}) for k in range(10)} == {32}          # every place takes every character


def test_the_public_answer_gives_nothing_away(tmp_path):
    before = api._REGISTRY_STORE, api._ALLOCATOR
    api._REGISTRY_STORE, api._ALLOCATOR = RegistryStore(str(tmp_path / "r.db")), None
    try:
        client = TestClient(api.app)
        body = {"parent_ulpin": "MH2700010001AA", "building_seq": "B0007", "cls": "U", "data_provenance": "SYNTHETIC", "geo_anchor": ANCHOR,
                "geometry": {"vertices": FLAT.vertices.tolist(), "faces": FLAT.faces.tolist()}}
        made = client.post("/allocate", json=body).json()
        r = client.get(f"/public/{made['public_id'].lower()}")
        assert r.status_code == 200 and r.json()["kind"] == "Unit"
        assert set(r.json()) == {"public_id", "kind", "status", "issued_by", "issued_on", "data_provenance", "note"}
        for secret in ("MH27", "B0007", made["rid"], made["nk_digest"], made["nk_locator"], "72.8", "18.99"):
            assert secret not in r.text
        assert client.get(f"/resolve/{made['rid']}").json()["public_id"] == made["public_id"]
        assert client.get(f"/resolve/{made['public_id']}").status_code == 404           # the way back is not public
        assert client.get(f"/public/{new_public_id('MH')}").status_code == 404
        wrong = made["public_id"][:-1] + ("0" if made["public_id"][-1] != "0" else "1")
        assert client.get(f"/public/{wrong}").status_code == 422
    finally:
        api._REGISTRY_STORE, api._ALLOCATOR = before


def test_a_new_version_keeps_the_public_id(tmp_path):
    allocator = ULPIN3DAllocator(RegistryStore(str(tmp_path / "r.db")))
    first = allocator.allocate("MH2700010001AA", "U", FLAT)
    again = allocator.allocate("MH2700010001AA", "U", FLAT, existing_rid=first.rid, old_mesh=FLAT)
    assert (again.rid, again.public_id, again.version) == (first.rid, first.public_id, 2)


def test_older_registries_get_public_ids(tmp_path):
    path = str(tmp_path / "r.db")
    store = RegistryStore(path)
    rid = ULPIN3DAllocator(store).allocate("KA2900010001BB", "U", FLAT, issuer_node_id="KA").rid
    store.close()
    with sqlite3.connect(path) as conn:
        conn.execute("DROP INDEX idx_objects_public")
        conn.execute("ALTER TABLE objects DROP COLUMN public_id")
    public_id = RegistryStore(path).resolve_rid(rid)["public_id"]
    assert is_public_id(public_id) and public_id.startswith("KA-")
    assert RegistryStore(path).resolve_rid(rid)["public_id"] == public_id


@pytest.mark.parametrize("state", ["", "M", "MAH", "12", None])
def test_an_odd_office_code_does_not_break_the_format(state):
    assert is_public_id(new_public_id(state)) and new_public_id(state).startswith("XX-")
