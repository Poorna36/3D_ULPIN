#!/usr/bin/env python3
"""Real outlines of all buildings on a campus, from OpenStreetMap.

    python backend/scripts/fetch_campus.py                      # DSCE in Bengaluru
    python backend/scripts/fetch_campus.py --campus WAY_ID --out FILE

Takes the campus outline (an OpenStreetMap way) and keeps every building whose middle lies inside it. The buildings are numbered
from north to south, so that people can talk about them. OpenStreetMap knows neither the names nor the floors of these buildings;
both come from backend/data/reference/dsce_blocks.yaml, and a building that is missing there has no height.
"""
import argparse
import json
import pathlib
import sys
import urllib.parse
import urllib.request
from datetime import date

from shapely.geometry import Polygon, mapping

ROOT = pathlib.Path(__file__).resolve().parents[2]
DSCE = 442048027
OUT = ROOT / "backend" / "data" / "reference" / "dsce_campus_osm.geojson"
SERVER = "https://overpass-api.de/api/interpreter"
QUERY = """[out:json][timeout:80];way({campus})->.c;.c out geom meta;.c map_to_area->.a;
(way["building"](area.a);relation["building"](area.a););out geom meta;"""


def ask(query: str) -> list[dict]:
    data = urllib.parse.urlencode({"data": query}).encode()
    request = urllib.request.Request(SERVER, data, {"User-Agent": "campus-outline-script"})
    with urllib.request.urlopen(request, timeout=100) as answer:
        return json.load(answer)["elements"]


def outline(element: dict) -> Polygon:
    """The outer ring. A courtyard is kept as a hole."""
    if element["type"] == "way":
        return Polygon([(p["lon"], p["lat"]) for p in element["geometry"]])
    rings = {"outer": [], "inner": []}
    for m in element["members"]:
        rings[m["role"]].append([(p["lon"], p["lat"]) for p in m["geometry"]])
    if len(rings["outer"]) != 1:
        raise ValueError(f"relation {element['id']} has {len(rings['outer'])} outer parts; look at it by hand")
    return Polygon(rings["outer"][0], rings["inner"])


def feature(shape: Polygon, e: dict, **more) -> dict:
    return {"type": "Feature", "geometry": mapping(shape), "properties": {
        **more, "osm": f"{e['type']}/{e['id']}", "osm_version": e["version"], "osm_changed": e["timestamp"][:10], "osm_tags": e["tags"], "data_provenance": "REAL"}}


def header() -> dict:
    return {"type": "FeatureCollection", "source": "OpenStreetMap, https://www.openstreetmap.org",
            "licence": "ODbL 1.0, (c) OpenStreetMap contributors", "read_on": date.today().isoformat()}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--campus", type=int, default=DSCE)
    ap.add_argument("--out", type=pathlib.Path, default=OUT)
    args = ap.parse_args()
    campus, *rest = ask(QUERY.format(campus=args.campus))
    ground = outline(campus)
    buildings = [(outline(e), e) for e in rest]
    buildings = [(shape, e) for shape, e in buildings if shape.is_valid and ground.contains(shape.representative_point())]
    if not buildings:
        sys.exit("No building found inside this outline.")
    buildings.sort(key=lambda b: (-round(b[0].centroid.y, 3), b[0].centroid.x))      # rows of about 100 m, west to east

    args.out.write_text(json.dumps({
        **header(),
        "campus": feature(ground, campus),
        "features": [feature(shape, e, number=k) for k, (shape, e) in enumerate(buildings, 1)],
    }, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(buildings)} buildings -> {args.out}")


if __name__ == "__main__":
    main()
