"""The demonstration records must never claim more than the project knows.

Until December 2026 they showed real, named buildings with unsourced violations, "verified" rights,
made-up examiner sign-offs and passes for checks that never ran (audit findings A17 and A18).
"""
import json
import pathlib
import re

import jsonschema
import numpy as np
import pytest
import trimesh
from fastapi.testclient import TestClient

from ulpin3d.api.main import app
from ulpin3d.api.demo.store import BUILDINGS_DB, PARCELS_DB

ROOT = pathlib.Path(__file__).resolve().parents[3]
SITE = ROOT / "frontend" / "src"
RECORDS = [b for city in BUILDINGS_DB.values() for b in city]
client = TestClient(app)


def test_no_record_claims_rights_approvals_or_findings():
    claims = {"tier_results", "explain_objects", "rrr_rights", "legacy_ids", "binding_record",
              "evidence_sufficiency", "validation_checks", "natural_key"}
    assert [b["name"] for b in RECORDS if claims & b.keys()] == []


def test_every_record_is_labelled_unverified_and_not_assessed():
    assert {b["data_label"] for b in RECORDS} == {"UNVERIFIED", "SYNTHETIC"}
    assert {b["validation_status"] for b in RECORDS} == {"NOT_ASSESSED"}
    assert {f["status"] for b in RECORDS for f in b["floors"]} == {"NOT_ASSESSED"}
    assert {p["data_provenance"] for ps in PARCELS_DB.values() for p in ps} == {"PROXY"}


@pytest.mark.parametrize("city", ["netherlands", "singapore"])     # the others: tests/integration/test_campus.py and test_india_cities.py
def test_site_and_server_hold_the_same_records(city):
    text = (SITE / "mock" / f"{city}_buildings.js").read_text(encoding="utf-8")
    site = json.loads(re.search(r"= (\[.*\]);\n\nexport default", text, re.S).group(1))
    server = [{k: v for k, v in b.items() if k not in ("footprint", "footprint_source")} for b in BUILDINGS_DB[city]]
    assert site == server


def test_the_site_contains_no_made_up_examiners_or_hashes():
    found = [f"{p.name}: {m}" for p in SITE.rglob("*.js*")
             for m in re.findall(r"EXAMINER-[A-Z]{2}[-\w]*|NK-SHA256-[-\w]+", p.read_text(encoding="utf-8"))]
    assert found == []


def test_hand_drawn_files_are_not_labelled_real():
    index = json.loads((ROOT / "backend" / "data" / "PROVENANCE_INDEX.json").read_text())
    drawn = [e for e in index if re.search(r"alignment|aqua_line|boundary|zones", e["source_id"])]
    assert len(drawn) == 7
    assert {e["data_provenance"] for e in drawn} == {"PROXY"}
    for e in drawn:
        features = json.loads((ROOT / e["file_path"]).read_text())["features"]
        assert {f["properties"]["data_provenance"] for f in features} == {"PROXY"}


def _solid(doc):
    geometry = next(iter(doc["CityObjects"].values()))["geometry"][0]
    t = doc["transform"]
    vertices = np.array(doc["vertices"]) * t["scale"] + t["translate"]
    faces = []
    for (ring, *holes) in geometry["boundaries"][0]:
        assert not holes
        if len(ring) == 4 or len(ring) == 3:
            faces += [[ring[0], ring[i], ring[i + 1]] for i in range(1, len(ring) - 1)]
        else:  # floor and roof outlines may be concave
            xy = vertices[ring][:, :2]
            tri = trimesh.creation.triangulate_polygon(__import__("shapely").Polygon(xy), engine="earcut")
            order = [[ring[int(np.argmin(np.linalg.norm(xy - tri[0][i], axis=1)))] for i in f] for f in tri[1]]
            normal = np.cross(vertices[order[0][1]] - vertices[order[0][0]], vertices[order[0][2]] - vertices[order[0][0]])
            up = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(xy, np.roll(xy, -1, 0))) > 0
            faces += [f if (normal[2] > 0) == up else f[::-1] for f in order]
    return trimesh.Trimesh(vertices, faces, process=False)


def test_exports_hold_real_geometry_or_are_refused():
    schema = json.loads((ROOT / "backend" / "tests" / "data" / "cityjson.min.schema.json").read_text())
    exported = refused = 0
    for b in RECORDS:
        r = client.get(f"/api/buildings/{b['building_id']}/export")
        if not b.get("footprint"):
            assert r.status_code == 409, b["name"]
            refused += 1
            continue
        doc = r.json()
        jsonschema.validate(doc, schema)
        mesh = _solid(doc)
        summary = client.get(f"/api/buildings/{b['building_id']}/export?format=ladm").json()["LA_SpatialUnit"]
        assert mesh.is_watertight and mesh.is_winding_consistent, b["name"]
        assert mesh.volume == pytest.approx(summary["volume_m3"], rel=0.01), b["name"]
        exported += 1
    assert (exported, refused) == (163, 18) and exported + refused == len(RECORDS)
