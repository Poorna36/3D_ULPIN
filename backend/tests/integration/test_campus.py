"""The campus: real outlines, floors only where somebody told us, and nothing guessed."""
import importlib.util
import json
import pathlib

import pytest
import yaml
from fastapi.testclient import TestClient
from shapely.geometry import Point, Polygon

from ulpin3d.api.demo import campus
from ulpin3d.api.main import app
from ulpin3d.identity.grammar import verify_check_symbol

ROOT = pathlib.Path(__file__).resolve().parents[3]
SITE = ROOT / "frontend" / "src" / "mock" / "dsce_buildings.js"
DATA = campus.load()
TOLD = yaml.safe_load(campus.BLOCKS.read_text(encoding="utf-8"))["blocks"]
MAP = json.loads(campus.OUTLINES.read_text(encoding="utf-8"))


def test_the_outlines_name_their_source_and_licence():
    assert "ODbL" in MAP["licence"] and "OpenStreetMap" in MAP["licence"] and MAP["read_on"]
    ground = Polygon(MAP["campus"]["geometry"]["coordinates"][0])
    for f in MAP["features"]:
        shape = Polygon(f["geometry"]["coordinates"][0])
        assert shape.is_valid and ground.contains(shape.representative_point()) and f["properties"]["osm"]
    assert [f["properties"]["number"] for f in MAP["features"]] == list(range(1, len(MAP["features"]) + 1))


def test_only_blocks_with_known_floors_get_floors_and_an_id():
    known = {n for n, block in TOLD.items() if block.get("floors")}
    assert {int(b["building_id"][-5:]) for b in DATA["buildings"]} == known
    assert {o["number"] for o in DATA["outlines"]} == {f["properties"]["number"] for f in MAP["features"]} - known
    assert not any(k in o for o in DATA["outlines"] for k in ("floors", "floor_count", "canonical_rid", "prototype_3d_id"))
    for b in DATA["buildings"]:
        assert b["floor_count"] == len(b["floors"]) == TOLD[int(b["building_id"][-5:])]["floors"]
        assert "assumed" in b["source"] and "not measured" in b["source"]


def test_the_other_blocks_have_the_height_of_the_satellite_or_none():
    seen = json.loads((campus.REFERENCE / "dsce_heights.json").read_text(encoding="utf-8"))
    assert "CC BY 4.0" in seen["source"]
    for o in DATA["outlines"]:
        m = seen["heights"][str(o["number"])]
        assert o["height"] == (m["high"] if m["area_m2"] >= 150 and m["presence"] >= 0.5 else None)
    flat = {o["number"] for o in DATA["outlines"] if o["height"] is None}
    assert flat == {2, 3, 4, 8, 9, 22, 23}                   # sheds and small houses


def test_records_are_unverified_and_have_a_valid_prototype_id():
    for b in DATA["buildings"]:
        assert (b["data_label"], b["validation_status"], b["confidence"]) == ("UNVERIFIED", "NOT_ASSESSED", "UNVERIFIED")
        assert verify_check_symbol(b["canonical_rid"])
        assert Polygon(b["footprint"]).contains(Point(b["lon"], b["lat"]))


def test_the_plate_has_the_area_of_the_outline():
    for b in DATA["buildings"]:
        area = campus._metres(b["footprint"], b["lon"], b["lat"]).area
        assert b["plate"]["w"] * b["plate"]["d"] == pytest.approx(area, rel=0.02) and b["plate"]["w"] >= b["plate"]["d"]


def test_the_bearing_follows_the_long_side():
    east = [[77.0, 13.0], [77.0009, 13.0], [77.0009, 13.0002], [77.0, 13.0002]]
    assert campus.plate(east, 77.0, 13.0)["bearing"] == pytest.approx(90, abs=0.2)
    north = [[77.0, 13.0], [77.0002, 13.0], [77.0002, 13.0009], [77.0, 13.0009]]
    assert campus.plate(north, 77.0, 13.0)["bearing"] % 180 == pytest.approx(0, abs=0.2)


def test_the_site_holds_the_same_records():
    spec = importlib.util.spec_from_file_location("campus_records", ROOT / "backend" / "scripts" / "campus_records.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    assert SITE.read_text(encoding="utf-8") == script.text(), "run python backend/scripts/campus_records.py"


def test_the_server_offers_the_campus():
    client = TestClient(app)
    assert client.get("/api/buildings?city=dsce").json() == DATA["buildings"]
    parcel, = client.get("/api/parcels?city=dsce").json()
    assert parcel["data_provenance"] == "PROXY" and "not a land parcel" in parcel["source"]
