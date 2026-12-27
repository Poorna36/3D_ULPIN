#!/usr/bin/env python3
"""Real outlines of the buildings and sites listed in backend/data/reference/india_cities.yaml, from OpenStreetMap.

    python backend/scripts/fetch_city.py                        # all cities in the list
    python backend/scripts/fetch_city.py hyderabad

Writes backend/data/reference/<city>_osm.geojson. Run backend/scripts/campus_records.py afterwards. `also_drawn` names the pieces that OpenStreetMap has
inside an outline, such as the floors of a stepped tower. The map layer of the neighbourhood has to leave them out as well. `moved_m` in the
list moves an outline that OpenStreetMap has in the wrong place, in metres east and north; the list says why.
"""
import argparse
import json
import math
import sys
import time

import yaml
from fetch_campus import ROOT, ask, feature, header, outline
from shapely.affinity import translate
from shapely.geometry import Polygon

REFERENCE = ROOT / "backend" / "data" / "reference"
LIST = REFERENCE / "india_cities.yaml"


def pieces(shapes: dict) -> dict[str, list[str]]:
    """Building parts, and further buildings, that lie at least 80% inside one of the outlines."""
    query = ""
    for shape in shapes.values():
        west, south, east, north = shape.bounds
        box = f"({south:.6f},{west:.6f},{north:.6f},{east:.6f})"
        query += f'way["building:part"]{box};way["building"]{box};'
    inside = {ident: [] for ident in shapes}
    for e in ask(f"[out:json][timeout:80];({query});out geom meta;"):
        points = [(p["lon"], p["lat"]) for p in e["geometry"]]
        part = Polygon(points) if len(points) > 3 else None
        if part is None or not part.is_valid or not part.area:
            continue
        for ident, shape in shapes.items():
            if part.intersection(shape).area > 0.8 * part.area:
                inside[ident].append(f"way/{e['id']}")
    return inside


def main() -> None:
    listed = yaml.safe_load(LIST.read_text(encoding="utf-8"))
    cities = [name for name, city in listed.items() if isinstance(city, dict) and "buildings" in city]
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("city", nargs="*", metavar="CITY", help=", ".join(cities))
    chosen = ap.parse_args().city or cities
    for k, city in enumerate(chosen):
        if city not in cities:
            sys.exit(f"{city} is not in {LIST.relative_to(ROOT)}")
        if k:
            time.sleep(5)                       # the server is free and shared
        wanted = [("building", b) for b in listed[city]["buildings"]] + [("site", s) for s in listed[city]["sites"]]
        ids = {kind: ",".join(e["osm"].split("/")[1] for _, e in wanted if e["osm"].startswith(kind)) for kind in ("way", "relation")}
        query = "".join(f"{kind}(id:{numbers});" for kind, numbers in ids.items() if numbers)
        found = {f"{e['type']}/{e['id']}": e for e in ask(f"[out:json][timeout:80];({query});out geom meta;")}
        missing = [e["osm"] for _, e in wanted if e["osm"] not in found]
        if missing:
            sys.exit(f"{city}: OpenStreetMap no longer has {', '.join(missing)}. Look at the list by hand.")
        features, shapes = [], {}
        for kind, entry in wanted:
            shape = outline(found[entry["osm"]])
            if not shape.is_valid:
                sys.exit(f"{city}: the outline of {entry['name']} crosses itself.")
            moved = {}
            if entry.get("moved_m"):
                east, north = entry["moved_m"]
                shape = translate(shape, east / 111_320 / math.cos(math.radians(shape.centroid.y)), north / 110_574)
                moved = {"moved_m": entry["moved_m"]}
            features.append(feature(shape, found[entry["osm"]], id=entry["id"], kind=kind, **moved))
            if kind == "building":
                shapes[entry["id"]] = shape
        time.sleep(5)
        inside = pieces(shapes)
        for f in features:
            p = f["properties"]
            if p["kind"] == "building":
                p["also_drawn"] = sorted(set(inside[p["id"]]) - {p["osm"]})
        out = REFERENCE / f"{city}_osm.geojson"
        out.write_text(json.dumps({**header(), "features": features}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{city}: {len(features)} outlines -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
