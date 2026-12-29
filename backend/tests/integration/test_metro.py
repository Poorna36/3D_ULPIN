"""Metro stations: real outlines, platform levels read from OpenStreetMap, and the rest said to be assumed."""
import importlib.util
import json
import pathlib

import pytest
import yaml
from fastapi.testclient import TestClient
from shapely.geometry import Point, Polygon, shape
from shapely.ops import unary_union

from ulpin3d.api.demo import metro
from ulpin3d.api.demo.store import BUILDINGS_DB
from ulpin3d.api.main import app
from ulpin3d.identity.grammar import parse_rid, verify_check_symbol

ROOT = pathlib.Path(__file__).resolve().parents[3]
CITY = "bengaluru"
LISTED = yaml.safe_load(metro.LIST.read_text(encoding="utf-8"))
DATA = metro.load(CITY)
MAP = metro.pieces(CITY)
STATIONS = {s["name"]: s for s in LISTED[CITY]["stations"]}


def test_the_pieces_name_their_source_and_licence():
    assert "ODbL" in MAP["licence"] and "OpenStreetMap" in MAP["licence"] and MAP["read_on"]
    for f in MAP["features"]:
        assert f["properties"]["osm"] and f["properties"]["data_provenance"] == "REAL"
        assert f["properties"]["kind"] in ("hall", "platform", "entrance")
    assert {s["name"] for s in MAP["stations"]} >= set(STATIONS)


def test_every_station_shown_has_a_platform_level_from_openstreetmap():
    for b in DATA["buildings"]:
        station = STATIONS[b["name"].removesuffix(" metro station")]
        drawn = sorted({int(f["properties"]["level"]) for f in MAP["features"]
                        if f["properties"]["station"] == station["name"] and f["properties"]["kind"] == "platform"
                        and f["properties"]["level"] is not None})
        assert drawn == sorted(station["platform_level"]) == b["platform_levels"]
        read = [f for f in b["floors"] if f["level_basis"] == "read from OpenStreetMap"]
        assert [f["level_index"] for f in read] == drawn
        assert all(f["label"] == metro.PLATFORM for f in read)
        assert "read on" in b["source"] and "assumed" in b["source"]


def test_a_station_is_only_shown_when_both_sources_agree_on_the_side_of_the_ground():
    for b in DATA["buildings"]:
        under = b["structure"] == "underground"
        assert b["is_underground"] == under
        assert all((k < 0) == under for k in b["platform_levels"]), b["name"]
        assert b["cls"] == ("T" if under else "E")
    removed = {r["name"]: r for r in LISTED[CITY]["removed"]}
    assert set(removed) == {"Chickpete", "Krishna Rajendra Market"}
    assert all(r["why"] for r in removed.values())
    assert not set(removed) & {b["name"].removesuffix(" metro station") for b in DATA["buildings"]}
    for name in removed:                                      # their platforms are mapped, they are left out on purpose
        assert any(f["properties"]["station"] == name for f in MAP["features"])


def test_the_levels_run_from_the_platform_to_the_street():
    step = LISTED["level_height_m"]
    for b in DATA["buildings"]:
        levels = [f["level_index"] for f in b["floors"]]
        assert levels == sorted(levels) and len(levels) == b["floor_count"] >= 2
        assert levels[-1] == (-1 if b["is_underground"] else max(b["platform_levels"]))
        assert levels[0] == (min(b["platform_levels"]) if b["is_underground"] else 0)
        for f in b["floors"]:
            assert f["z_max"] - f["z_min"] == pytest.approx(step)
            assert f["z_min"] == pytest.approx(b["ground_elevation"] + f["level_index"] * step)
        assert b["height"] < 0 if b["is_underground"] else b["height"] > 0


def test_every_station_and_every_level_has_an_identifier_that_checks_out():
    rids = [b["canonical_rid"] for b in DATA["buildings"]] + [f["rid"] for b in DATA["buildings"] for f in b["floors"]]
    assert len(set(rids)) == len(rids)
    assert all(verify_check_symbol(r) for r in rids)
    for b in DATA["buildings"]:
        assert parse_rid(b["canonical_rid"]).ulpin14 == b["parent_ulpin"]
        assert all(parse_rid(f["rid"]).cls == "L" for f in b["floors"])
    parents = {b["parent_ulpin"] for b in DATA["buildings"]}
    assert len(parents) == len(DATA["buildings"]), "every station stands on an invented parcel of its own"


def test_no_station_brings_a_parcel_of_its_own():
    assert "parcels" not in DATA
    sites = TestClient(app).get(f"/api/parcels?city={CITY}").json()
    assert not {s["parcel_id"] for s in sites} & {b["parent_ulpin"] for b in DATA["buildings"]}


def test_records_are_unverified_and_stand_on_their_own_outline():
    for b in DATA["buildings"]:
        assert (b["data_label"], b["validation_status"], b["confidence"]) == ("UNVERIFIED", "NOT_ASSESSED", "UNVERIFIED")
        assert all(f["status"] == "NOT_ASSESSED" for f in b["floors"])
        shape = Polygon(b["footprint"])
        assert shape.is_valid and shape.contains(Point(b["lon"], b["lat"]))
        assert b["plate"]["w"] >= b["plate"]["d"] > 0


def test_the_outline_of_a_station_is_the_hall_its_platforms_stand_in():
    for b in DATA["buildings"]:
        name = b["name"].removesuffix(" metro station")
        hall = [f for f in MAP["features"] if f["properties"]["station"] == name and f["properties"]["kind"] == "hall"]
        platforms = unary_union([shape(f["geometry"]).buffer(1e-7) for f in MAP["features"]
                                 if f["properties"]["station"] == name and f["properties"]["kind"] == "platform"])
        assert Polygon(b["footprint"]).buffer(0).intersects(platforms), b["name"]
        if len(hall) > 1:                                   # several halls stand around a station; the largest is not always ours
            assert "the hall its platforms stand in" in b["source"]


def test_the_only_rooms_that_were_not_invented_are_the_platforms():
    plans = metro.plans(CITY)
    shown = {b["building_id"]: b for b in DATA["buildings"]}
    assert set(plans) <= set(shown) and plans
    for ident, plan in plans.items():
        b, size = shown[ident], plan["plate"]
        assert plan["kind"] == "plan" and "OpenStreetMap drew them" in plan["source"]
        for key, rooms in plan["levels"].items():
            floor = b["floors"][key] if b["is_underground"] else next(f for f in b["floors"] if f["level_index"] == key)
            assert floor["label"] == metro.PLATFORM, "only a platform level has rooms nobody invented"
            for r in rooms:
                assert r["type"] == "platform" and r["osm"].startswith("way/") and r["label"]
                assert 2 <= r["d"] <= 12, f"{b['name']}: a platform {r['d']} m wide is not a platform"
                assert 0 <= r["x"] and r["x"] + r["w"] <= size["w"] + 0.01, b["name"]
                assert 0 <= r["z"] and r["z"] + r["d"] <= size["d"] + 0.01, b["name"]


def test_a_platform_drawn_as_a_line_gets_no_room_and_no_area():
    lines = {f["properties"]["station"] for f in MAP["features"]
             if f["properties"]["kind"] == "platform" and f["geometry"]["type"] != "Polygon"}
    without = {b["name"].removesuffix(" metro station") for b in DATA["buildings"] if b["building_id"] not in metro.plans(CITY)}
    assert without and without <= lines


def test_a_level_whose_platforms_lie_across_the_station_keeps_invented_rooms():
    """Majestic crosses two lines over each other, and a rectangle square to the floor cannot hold both."""
    plan = metro.plans(CITY)["BLR-MET-00015"]
    assert list(plan["levels"]) == [0] and "run across the station" in plan["source"]


def test_the_server_offers_a_plan_only_where_there_is_one():
    client = TestClient(app)
    plans = metro.plans(CITY)
    for b in DATA["buildings"]:
        r = client.get(f"/api/buildings/{b['building_id']}/plan")
        if b["building_id"] in plans:
            assert r.status_code == 200 and r.json()["levels"]
        else:
            assert r.status_code == 404 and "invented" in r.json()["detail"]
    assert client.get("/api/buildings/BLR-BLD-00002/plan").status_code == 404


def test_the_site_holds_the_same_rooms_and_calls_them_a_plan():
    text = (ROOT / "frontend" / "src" / "mock" / "known_rooms.js").read_text(encoding="utf-8")
    site = json.loads(text.split("const knownRooms = ")[1].split(";\n\nexport default")[0])
    assert {k: v for k, v in site.items() if k.startswith("BLR-MET-")} == json.loads(json.dumps(metro.plans(CITY)))
    known = (ROOT / "frontend" / "src" / "data" / "knownRooms.js").read_text(encoding="utf-8")
    assert "mock/known_rooms.js" in known, "the views would not find the platforms"


def test_the_site_holds_the_same_records_and_leaves_our_halls_to_us():
    spec = importlib.util.spec_from_file_location("campus_records", ROOT / "backend" / "scripts" / "campus_records.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    assert script.SITES.read_text(encoding="utf-8") == script.sites_text(), "run python backend/scripts/campus_records.py"
    text = (ROOT / "frontend" / "src" / "mock" / "india_sites.js").read_text(encoding="utf-8")
    assert set(metro.drawn(CITY)) <= set(json.loads(text.split("DRAWN_WAYS = ")[1].rstrip(";\n"))[CITY])


def test_the_server_offers_the_stations_behind_the_buildings_of_the_city():
    client = TestClient(app)
    shown = client.get(f"/api/buildings?city={CITY}").json()
    assert [b for b in shown if b["building_id"].startswith("BLR-MET-")] == DATA["buildings"]
    assert shown[-len(DATA["buildings"]):] == DATA["buildings"]
    assert [b["building_id"] for b in BUILDINGS_DB[CITY]][-1] == DATA["buildings"][-1]["building_id"]
