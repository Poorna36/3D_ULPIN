"""Real Overture outlines on pilot buildings; synthetic placeholders labelled as such."""
import json
from pathlib import Path

import pytest
from shapely.geometry import Point, Polygon

from ulpin3d.evidence.provenance import LedgerStore, ProvenanceRecord
from ulpin3d.reconstruction.photogrammetry.validation.engine import TopologyValidationEngine
from ulpin3d.api.demo import store

DATA = Path(__file__).resolve().parents[2] / "data"


def test_attached_footprints_are_valid_and_attributed():
    if not (DATA / "reference" / "pilot_footprints_overture.geojson").exists():
        pytest.skip("footprint file not generated")
    attached = [b for city in ("netherlands", "singapore") for b in store.BUILDINGS_DB[city] if b.get("footprint_source")]
    assert len(attached) == store.FOOTPRINTS_ATTACHED > 0
    for b in attached:
        poly = Polygon(b["footprint"])
        assert poly.is_valid and len(b["footprint"]) >= 3
        src = b["footprint_source"]
        assert src["dataset"] == "Overture Maps buildings" and src["overture_id"] and src["upstream"]
        if src["match"] == "contains":
            assert poly.contains(Point(b["lon"], b["lat"]))
        else:
            assert src["distance_m"] <= 15


def test_matched_building_geometry_now_verifiable():
    b = next((b for bs in store.BUILDINGS_DB.values() for b in bs if b.get("footprint_source")), None)
    if b is None:
        pytest.skip("no footprints attached")
    r = TopologyValidationEngine().validate_building_volume(b, None)
    checks = {c["id"]: c["status"] for c in r["checks"]}
    assert checks["CHK_2D_RING"] == "PASS" and checks["CHK_2D_AREA"] == "PASS"


def test_unverified_hero_records_ingest_as_unverified(tmp_path):
    index = json.loads((DATA / "PROVENANCE_INDEX.json").read_text())
    heroes = [e for e in index if e["file_path"].endswith("_hero_tower.json")]
    assert len(heroes) == 4
    ledger = LedgerStore(str(tmp_path / "ledger.db"))
    for e in heroes:
        assert e["data_provenance"] == "UNVERIFIED"
        assert json.loads((DATA.parents[1] / e["file_path"]).read_text())["data_provenance"] == "UNVERIFIED"
        ledger.log(ProvenanceRecord(e["source_id"], e["file_path"], "UNVERIFIED", e["crs"], e["datum"],
                                    None, None, e["license"], "2026-12-06T00:00:00Z"))
        assert ledger.get(e["source_id"]).data_provenance == "UNVERIFIED"


def test_placeholder_data_is_not_labelled_real():
    for z in ("mz1", "mz2", "bz1", "bz2"):
        fc = json.loads((DATA / "synthetic" / f"{z}_placeholder_footprints.geojson").read_text())
        assert {f["properties"]["data_provenance"] for f in fc["features"]} == {"SYNTHETIC"}
        assert json.loads((DATA / "metadata" / f"bhuvan_dem_{z}.json").read_text())["data_provenance"] == "METADATA_ONLY"
    index = json.loads((DATA / "PROVENANCE_INDEX.json").read_text())
    assert all(e["data_provenance"] != "REAL" for e in index if "_placeholder_footprints" in e["file_path"])


def compared_with_a_second_source():
    """How many demonstration buildings Overture knows more about, and the names of those on which it agrees within 15%.
    The branch papers-and-docs checks its page about the limits against this."""
    second = {f["properties"]["building_id"]: f["properties"] for f in
              json.loads((DATA / "reference" / "pilot_footprints_overture.geojson").read_text(encoding="utf-8"))["features"]}
    agree, compared = [], 0
    for b in (b for bs in store.BUILDINGS_DB.values() for b in bs):
        other = second.get(b["building_id"], {})
        pairs = [(other[theirs], b[ours]) for theirs, ours in (("num_floors", "floor_count"), ("height_m", "height")) if other.get(theirs)]
        compared += bool(pairs)
        if pairs and all(abs(x - y) <= 0.15 * max(x, y) for x, y in pairs):
            agree.append(b["name"])
    return compared, agree


def test_the_live_demo_shows_a_building_on_which_the_sources_agree():
    compared, agree = compared_with_a_second_source()
    assert compared > len(agree)
    assert "Marina One — East Tower (Residences)" in agree
