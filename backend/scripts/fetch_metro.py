#!/usr/bin/env python3
"""Real metro stations from OpenStreetMap: their halls, their platforms and the level each platform lies on.

    python backend/scripts/fetch_metro.py                           # Namma Metro in Bengaluru
    python backend/scripts/fetch_metro.py --city hyderabad --area "Hyderabad" --out FILE

A metro station is the clearest three-dimensional property there is: the street belongs to one owner, the hall below or above it to
another, and the platform to a third. OpenStreetMap maps the platforms of many of them with a `level`, which is the one number this
project cannot otherwise get for a building nobody may enter.

Only a station whose own platforms carry a level is written out. The pieces are joined to the nearest station within `--reach` metres,
which is how OpenStreetMap leaves them: the station is a point, and the halls, platforms and entrances around it are separate.
"""
import argparse
import json
import math
import pathlib
import urllib.parse
import urllib.request
from datetime import date
from typing import Any, Dict, List, Optional, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "backend" / "data" / "reference"
SERVER = "https://overpass-api.de/api/interpreter"
QUERY = """[out:json][timeout:240];
area["name"="{area}"]["admin_level"~"7|8"]->.a;
(node["station"="subway"](area.a);way["station"="subway"](area.a);relation["station"="subway"](area.a););
out center tags;
(way["building"="train_station"](area.a);way["railway"="platform"](area.a);node["railway"="subway_entrance"](area.a););
out geom tags;
"""


def ask(query: str) -> List[dict]:
    data = urllib.parse.urlencode({"data": query}).encode()
    request = urllib.request.Request(SERVER, data, {"User-Agent": "metro-station-script"})
    with urllib.request.urlopen(request, timeout=260) as answer:
        return json.load(answer)["elements"]


def middle(e: dict) -> Optional[Tuple[float, float]]:
    if e["type"] == "node":
        return e["lon"], e["lat"]
    if e.get("center"):
        return e["center"]["lon"], e["center"]["lat"]
    if e.get("geometry"):
        points = [(p["lon"], p["lat"]) for p in e["geometry"]]
        return sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)
    return None


def metres(a: Tuple[float, float], b: Tuple[float, float]) -> float:
    return math.hypot((a[0] - b[0]) * 111_320 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 110_574)


def level_of(tags: Dict[str, str]) -> Optional[float]:
    """The `level` of a piece, when it names one whole level. `-2;-1` means it runs through several, which we leave alone."""
    text = tags.get("level")
    try:
        return float(text) if text is not None and ";" not in text else None
    except ValueError:
        return None


def ring(e: dict) -> List[List[float]]:
    points = [[round(p["lon"], 7), round(p["lat"], 7)] for p in e["geometry"]]
    return points[:-1] if len(points) > 2 and points[0] == points[-1] else points


def kind_of(tags: Dict[str, str]) -> Optional[str]:
    if tags.get("railway") == "platform":
        return "platform"
    if tags.get("building") == "train_station":
        return "hall"
    if tags.get("railway") == "subway_entrance":
        return "entrance"
    return None


def feature(e: dict, station: str, kind: str) -> Dict[str, Any]:
    point = middle(e)
    shape = ({"type": "Point", "coordinates": [round(point[0], 7), round(point[1], 7)]} if e["type"] == "node"
             else {"type": "Polygon" if kind != "platform" or len(ring(e)) > 3 else "LineString", "coordinates": [ring(e)]})
    if shape["type"] == "LineString":
        shape["coordinates"] = shape["coordinates"][0]
    return {"type": "Feature", "geometry": shape, "properties": {
        "station": station, "kind": kind, "level": level_of(e.get("tags", {})), "osm": f"{e['type']}/{e['id']}",
        "osm_tags": e.get("tags", {}), "data_provenance": "REAL"}}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--city", default="bengaluru")
    ap.add_argument("--area", default="Bengaluru", help="name of the area in OpenStreetMap")
    ap.add_argument("--reach", type=float, default=250.0, help="metres within which a piece belongs to a station")
    ap.add_argument("--out", type=pathlib.Path)
    args = ap.parse_args()
    out = args.out or REFERENCE / f"{args.city}_metro_osm.geojson"

    everything = ask(QUERY.format(area=args.area))
    stations = [e for e in everything if e.get("tags", {}).get("station") == "subway" and e.get("tags", {}).get("name")]
    places = {e["id"]: middle(e) for e in stations}
    held: Dict[int, List[dict]] = {e["id"]: [] for e in stations}

    for e in everything:
        kind, here = kind_of(e.get("tags", {})), middle(e)
        if kind is None or here is None or (e["type"] != "node" and not e.get("geometry")):
            continue              # a station drawn as a way comes back twice, once with its middle only; that copy has no outline
        near = [(metres(here, there), i) for i, there in places.items() if there is not None]
        far, closest = min(near) if near else (math.inf, None)
        if far <= args.reach:
            held[closest].append(feature(e, "", kind))

    twice = {n for n in (e["tags"]["name"] for e in stations) if sum(1 for e in stations if e["tags"]["name"] == n) > 1}
    out_stations, features = [], []
    for e in sorted(stations, key=lambda s: s["tags"]["name"]):
        tags, pieces = e["tags"], held[e["id"]]
        levels = sorted({p["properties"]["level"] for p in pieces if p["properties"]["kind"] == "platform"
                         and p["properties"]["level"] is not None})
        if not levels:
            continue                                   # no platform of its own with a level: nothing to say about its levels
        name = tags["name"]
        if name in twice:
            # The pieces of a station are kept under its name, so two stations of one name would be merged into a station that is not there.
            print(f"left out: more than one station is called {name!r}; tell them apart in OpenStreetMap first")
            continue
        for p in pieces:
            p["properties"]["station"] = name
        lon, lat = places[e["id"]]
        out_stations.append({"name": name, "osm": f"{e['type']}/{e['id']}", "lon": round(lon, 6), "lat": round(lat, 6),
                             "platform_levels": levels, "osm_tags": tags,
                             "pieces": {k: sum(1 for p in pieces if p["properties"]["kind"] == k) for k in ("hall", "platform", "entrance")}})
        features += pieces

    out.write_text(json.dumps({
        "type": "FeatureCollection",
        "source": "OpenStreetMap, https://www.openstreetmap.org",
        "licence": "ODbL 1.0, (c) OpenStreetMap contributors",
        "read_on": date.today().isoformat(),
        "city": args.city,
        "joined_within_m": args.reach,
        "stations": out_stations,
        "features": features,
    }, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    where = out.relative_to(ROOT) if out.resolve().is_relative_to(ROOT) else out
    print(f"{len(out_stations)} stations with a platform level, {len(features)} pieces -> {where}")


if __name__ == "__main__":
    main()
