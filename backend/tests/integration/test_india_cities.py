"""Bengaluru, Mumbai and Hyderabad: every number names an open source, nothing unconfirmed is shown, and kept buildings keep their IDs."""
import importlib.util
import json
import math
import pathlib
import re

import pytest
from fastapi.testclient import TestClient
from shapely.geometry import Point, Polygon

from ulpin3d.api.demo import cities
from ulpin3d.api.demo.store import BUILDINGS_DB
from ulpin3d.api.main import app
from ulpin3d.identity.grammar import verify_check_symbol
from ulpin3d.paths import REFERENCE

ROOT = pathlib.Path(__file__).resolve().parents[3]
LISTED = cities.listed()
CITIES = cities.names()
FILES = {c: json.loads((REFERENCE / f"{c}_osm.geojson").read_text(encoding="utf-8")) for c in CITIES}
OSM = {f["properties"]["id"]: f["properties"] for file in FILES.values() for f in file["features"]}
ENTRY = {e["id"]: e for c in CITIES for e in LISTED[c]["buildings"]}
HEIGHTS = {c: json.loads((REFERENCE / f"{c}_heights.json").read_text(encoding="utf-8")) for c in CITIES}
SEEN = {k: v for file in HEIGHTS.values() for k, v in file["heights"].items()}
RECORDS = [b for c in CITIES for b in cities.load(c)["buildings"]]
client = TestClient(app)


def test_the_cities_and_their_licence():
    assert CITIES == ["mumbai", "bengaluru", "hyderabad"]
    for file in FILES.values():
        assert "ODbL" in file["licence"] and "OpenStreetMap" in file["licence"] and file["read_on"]


@pytest.mark.parametrize("b", RECORDS, ids=lambda b: b["building_id"])
def test_every_number_is_the_one_its_source_gives(b):
    entry, tags, seen = ENTRY[b["building_id"]], OSM[b["building_id"]]["osm_tags"], SEEN.get(b["building_id"])
    source, take = b["source"], entry.get("take", [])
    wiki, also, stated = (entry.get(k) or [None, None] for k in ("wp", "also", "stated"))
    floors = re.search(r"Floors: (\d+) \(", source)
    assert re.search(rf"OpenStreetMap {entry['osm']}( \(moved\))?\.", source) and int(floors[1]) == b["floor_count"]
    assert b["floor_count"] in {int(tags.get("building:levels", 0)), wiki[0], also[0] if "also" in take else None}
    # The height, by the rules at the top of the list
    named = {v for v in (stated[0], entry.get("height"), float(tags.get("height", 0)) or None, wiki[1]) if v}
    clear = seen and seen["presence"] >= 0.5 and seen["area_m2"] >= 150 and not entry.get("unfinished")
    if b["height_basis"] == "stated":
        assert b["height"] in named
    elif b["height_basis"] == "satellite":
        assert clear and seen["high"] < 85 and (not named or "satellite" in take)
        assert b["height"] == seen["middle" if entry.get("satellite") == "middle" else "high"] and "Google" in source
    else:
        lowest = seen["high"] if clear else 0
        assert not named and (lowest == 0 or lowest >= 85)
        assert b["height"] == max(round(b["floor_count"] * LISTED["storey_height_m"][entry["use"]], 1), lowest)
        assert "assumed" in source or "at least" in source
    if entry.get("wp"):
        assert re.search(r"Wikipedia: .+, revision \d+$", source)
    assert [x["url"] for x in b.get("links", [])] == [v[2] for v in (also, stated) if v[0]]
    # Whoever departs from the usual order says why.
    if take or "height" in entry or "satellite" in entry or "moved_m" in entry:
        assert entry["why"]


def test_a_height_that_differs_clearly_from_the_satellite_is_explained():
    """The satellite cannot see more than about 85 m, and it sees unfinished towers too low."""
    for b in RECORDS:
        entry, seen = ENTRY[b["building_id"]], SEEN[b["building_id"]]
        too_low = b["height"] < seen["high"] - max(8, 0.15 * b["height"])
        too_high = seen["high"] < 85 and b["height"] > seen["high"] + max(8, 0.15 * b["height"])
        if (too_low or too_high) and not entry.get("unfinished"):
            assert entry.get("why"), f"{b['name']}: {b['height']} m, the satellite saw {seen['high']} m"


def test_storeys_have_a_believable_height():
    odd = {b["name"]: round(b["height"] / b["floor_count"], 1) for b in RECORDS if not 2.8 <= b["height"] / b["floor_count"] <= 5.8}
    assert odd == {"Antilia": 6.3, "Du Parc Trinity": 5.8}            # known for its high rooms; explained in its record


def test_unfinished_towers_say_so():
    unfinished = {b["name"]: b for b in RECORDS if b.get("unfinished")}
    assert set(unfinished) == {"Yoo Hyderabad", "Palais Royale", "Lodha Adrina"}
    assert all("Not finished: " in b["source"] and "Satellite" not in b["source"] for b in unfinished.values())


def test_the_satellite_heights_name_their_source():
    for file in HEIGHTS.values():
        assert "Google Open Buildings 2.5D Temporal, CC BY 4.0" == file["source"] and file["link"].startswith("https://") and file["seen_in"] == "June 2023"


def test_two_sources_that_disagree_are_both_named():
    for b in RECORDS:
        levels, wiki = OSM[b["building_id"]]["osm_tags"].get("building:levels"), (ENTRY[b["building_id"]].get("wp") or [None])[0]
        if levels and wiki and int(levels) != wiki:
            assert re.search(r"Floors: (\d+) \((OpenStreetMap; Wikipedia|Wikipedia; OpenStreetMap): (?!\1\b)\d+", b["source"]), b["name"]


def test_records_are_unverified_and_stand_on_their_outline():
    for b in RECORDS:
        assert (b["data_label"], b["validation_status"], b["confidence"]) == ("UNVERIFIED", "NOT_ASSESSED", "UNVERIFIED")
        assert Polygon(b["footprint"]).is_valid and Polygon(b["footprint"]).contains(Point(b["lon"], b["lat"]))
        assert [f["level_index"] for f in b["floors"]] == list(range(b["floor_count"]))
        assert b["floors"][-1]["z_max"] == pytest.approx(b["roof_elevation"], abs=0.1) and b["use"] in {"homes", "office", "hotel"}


def test_ids_are_unique_and_old_ones_stay():
    everything = [b for c in CITIES for b in BUILDINGS_DB[c]]
    for key in ("building_id", "canonical_rid", "parent_ulpin", "prototype_3d_id"):
        assert len({b[key] for b in everything}) == len(everything), key
    assert all(verify_check_symbol(b["canonical_rid"]) for b in everything)
    known = {b["building_id"]: b["canonical_rid"] for b in everything}
    assert known["MUM-BLD-00001"] == "IN-MH-MUM-0000-B0001-B00001-3" and known["BLR-BLD-00019"] == "IN-KA-BLR-0000-B0021-B00001-E"
    assert known["MUM-BLD-00020"] == "IN-MH-MUM-0000-B0020-B00001-Q" and known["BLR-BLD-00017"] == "IN-KA-BLR-0000-B0017-B00001-A"


def test_what_no_source_confirms_is_gone_and_its_number_is_not_used_again():
    removed = {r["id"]: r for c in CITIES for r in LISTED[c]["removed"]}
    assert len(removed) == 21 and all(r["why"] for r in removed.values())
    assert not removed.keys() & {b["building_id"] for bs in BUILDINGS_DB.values() for b in bs}
    kept = {i for i, e in ENTRY.items() if e.get("was")}
    assert len(kept) == 20
    for code, last in (("BLR", 21), ("MUM", 20)):
        assert {i for i in kept | removed.keys() if i.startswith(code)} == {f"{code}-BLD-{n:05d}" for n in range(1, last + 1)}


def test_only_the_drawn_underground_examples_are_left_of_the_old_records():
    others = [b for c in CITIES for b in BUILDINGS_DB[c] if b["building_id"] not in ENTRY and "-MET-" not in b["building_id"]]
    assert len(others) == 4 and {b["building_id"][:3] for b in others} == {"MUM"}
    for b in others:
        assert b["is_underground"] and b["data_label"] == "SYNTHETIC" and not b.get("footprint")


def what_the_sources_say():
    """Numbers for the page about the limits. The branch papers-and-docs checks its text against them."""
    both = [(int(levels), e["wp"][0]) for i, e in ENTRY.items() if e.get("wp") and (levels := OSM[i]["osm_tags"].get("building:levels"))]
    records, old = {b["building_id"]: b for b in RECORDS}, {i: e["was"] for i, e in ENTRY.items() if e.get("was")}
    moved = [math.hypot((records[i]["lon"] - lon) * 111_320 * math.cos(math.radians(lat)), (records[i]["lat"] - lat) * 110_574) for i, (_, _, lat, lon) in old.items()]
    basis = [b["height_basis"] for b in RECORDS]
    return {"heights stated": basis.count("stated"), "heights from space": basis.count("satellite"), "heights assumed": basis.count("assumed"), "buildings": len(ENTRY), "both sources": len(both), "of these different": sum(a != b for a, b in both), "old and kept": len(old),
            "moved by at least m": round(min(moved)), "moved by at most km": round(max(moved) / 1000),
            "old with wrong floors": sum(records[i]["floor_count"] != was[0] for i, was in old.items())}


def test_the_old_records_were_moved_and_corrected():
    said = what_the_sources_say()
    assert said["moved by at least m"] > 50 and said["old with wrong floors"] == 6


def test_sites_are_not_called_land_parcels():
    for c in CITIES:
        for p in client.get(f"/api/parcels?city={c}").json():
            assert p["data_provenance"] == "PROXY" and "not a land parcel" in p["source"] and Polygon(p["coordinates"]).is_valid


def test_the_site_holds_the_same_records():
    spec = importlib.util.spec_from_file_location("campus_records", ROOT / "backend" / "scripts" / "campus_records.py")
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    assert script.SITES.read_text(encoding="utf-8") == script.sites_text(), "run python backend/scripts/campus_records.py"
    for c in CITIES:
        text = (script.MOCK / f"{c}_buildings.js").read_text(encoding="utf-8")
        assert text == script.city_text(c), "run python backend/scripts/campus_records.py"
        assert json.loads(re.search(r"= (\[.*\]);\n\nexport default", text, re.S).group(1)) == BUILDINGS_DB[c] == client.get(f"/api/buildings?city={c}").json()
