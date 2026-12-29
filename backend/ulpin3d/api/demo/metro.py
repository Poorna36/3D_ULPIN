"""Demonstration records of metro stations: real outlines and real platform levels from OpenStreetMap, the rest said to be assumed.

A station is the plainest three-dimensional property this project has. The street belongs to the city, the hall under or over it to the
metro company, and the platform below that to the same company again, as another object with another use. A flat ULPIN cannot tell the
three apart; here each level gets an identifier of its own.

backend/data/reference/india_metro.yaml lists the stations and explains the rules, backend/data/reference/<city>_metro_osm.geojson holds
the halls, platforms and entrances. frontend/src/mock/<city>_metro.js holds the same records, written by backend/scripts/campus_records.py.
"""
import json
import math
from functools import lru_cache
from typing import Any, Dict, List, Optional, Tuple

import yaml
from shapely.geometry import MultiPoint, Polygon, shape
from shapely.ops import unary_union

from ulpin3d.api.demo.campus import _metres, plate
from ulpin3d.identity.grammar import format_rid
from ulpin3d.paths import REFERENCE

LIST = REFERENCE / "india_metro.yaml"
PLATFORM, CONCOURSE, STREET = "Platform Level", "Concourse", "Street Level"
ASKEW = 10.0                           # degrees a platform may lie off the axis of its station before a rectangle would lie about it


def parcel_of(code: str, number: int) -> str:
    """An invented parcel for one station, 14 characters like a ULPIN. Every station stands on a site of its own."""
    return f"IN{code}MET{number:06d}"


def listed() -> Dict[str, Any]:
    return yaml.safe_load(LIST.read_text(encoding="utf-8"))


def names() -> List[str]:
    return [name for name, city in listed().items() if isinstance(city, dict) and "stations" in city]


def pieces(city: str) -> Dict[str, Any]:
    return json.loads((REFERENCE / f"{city}_metro_osm.geojson").read_text(encoding="utf-8"))


def drawn(city: str) -> List[int]:
    """Numbers of the OpenStreetMap ways our own stations replace on the map: the halls of every station we show."""
    shown = {s["name"] for s in listed()[city]["stations"]}
    return sorted({int(f["properties"]["osm"].split("/")[1]) for f in pieces(city)["features"]
                   if f["properties"]["kind"] == "hall" and f["properties"]["station"] in shown})


def levels_of(structure: str, platform_level: int) -> List[int]:
    """The levels the station holds, from the platform to the street.

    An elevated station stands on the street, so level 0 is part of it. An underground one reaches the street through entrances that are
    not a level of their own, so it ends at the concourse.
    """
    return list(range(platform_level, 0)) if structure == "underground" else list(range(0, platform_level + 1))


def label_of(level: int, platforms: List[int]) -> str:
    """A level OpenStreetMap drew a platform on is a platform level, whatever else it would be called."""
    return PLATFORM if level in platforms else STREET if level == 0 else CONCOURSE if abs(level) == 1 else f"Level {level}"


def _ring(feature: Dict[str, Any]) -> Optional[List[List[float]]]:
    """The outline of a piece, or None when it was drawn as a line and so has no width."""
    if feature["geometry"]["type"] != "Polygon":
        return None
    points = feature["geometry"]["coordinates"][0]
    return [[round(x, 7), round(y, 7)] for x, y in (points[:-1] if points[0] == points[-1] else points)]


def outline(halls: List[Dict[str, Any]], platforms: List[Dict[str, Any]]) -> Tuple[List[List[float]], str]:
    """(outline of the station, where it comes from): the hall the platforms stand in.

    Not the largest hall. A station often has several around it, and at Mahatma Gandhi Road the largest of the four is another
    structure a level below that holds no platform at all. When no hall holds them, the platforms speak for themselves.
    """
    drawn = [shape(f["geometry"]) for f in platforms]
    under = unary_union([g.buffer(1e-7) for g in drawn]) if drawn else None
    holds = max(halls, key=lambda f: shape(f["geometry"]).buffer(0).intersection(under).area, default=None) if under else None
    if holds is not None and shape(holds["geometry"]).buffer(0).intersection(under).area > 0:
        return _ring(holds), f"OpenStreetMap {holds['properties']['osm']}, the hall its platforms stand in"
    hull = MultiPoint([p for g in drawn for p in (g.exterior.coords if g.geom_type == "Polygon" else g.coords)]).convex_hull
    ring = [[round(x, 7), round(y, 7)] for x, y in hull.exterior.coords[:-1]]
    return ring, "the smallest outline around its platforms in OpenStreetMap, because no hall of its own holds them"


def load(city: str) -> Dict[str, List[dict]]:
    """`buildings`, one for each station. There are no parcels: a station stands on an invented one of its own, and an outline
    around it would only repeat the footprint of the station itself."""
    everything = listed()
    here, step = everything[city], everything["level_height_m"]
    ground, found = here["ground_m"], pieces(city)
    held: Dict[str, List[dict]] = {}
    for f in found["features"]:
        held.setdefault(f["properties"]["station"], []).append(f)

    buildings = []
    for station in here["stations"]:
        mine = held.get(station["name"], [])
        halls = [f for f in mine if f["properties"]["kind"] == "hall" and _ring(f)]
        platforms = [f for f in mine if f["properties"]["kind"] == "platform"]
        entrances = [f for f in mine if f["properties"]["kind"] == "entrance"]
        read = sorted({int(f["properties"]["level"]) for f in platforms if f["properties"]["level"] is not None})
        if read != sorted(station["platform_level"]):
            raise ValueError(f"{station['name']}: OpenStreetMap now puts its platforms on level {read}, not {station['platform_level']}; "
                             f"look at it and change india_metro.yaml")

        deepest, highest = min(read), max(read)
        platform_level = deepest if station["structure"] == "underground" else highest
        levels = levels_of(station["structure"], platform_level)
        ring, where = outline(halls, platforms)
        middle = Polygon(ring).representative_point()
        lon, lat = round(middle.x, 6), round(middle.y, 6)
        under = station["structure"] == "underground"
        floor, roof = ground + min(levels) * step, ground + (max(levels) + 1) * step
        number, line = int(station["id"][-5:]), station["line"]
        cls = "T" if under else "E"
        parcel, seq = parcel_of(here["code"], number), f"B{number:04d}"
        shows = " and ".join(f"level {v:g}" for v in read)
        says = ", ".join(everything["wikipedia"][name] for name in line.split(" and "))

        buildings.append({
            "building_id": station["id"], "name": f"{station['name']} metro station", "city": city,
            "lat": lat, "lon": lon,
            "ground_elevation": ground, "roof_elevation": round(ground if under else roof, 1),
            "height": round((floor - ground) if under else (roof - ground), 1),
            "floor_count": len(levels),
            "source": (f"Outline: {where}. Platforms: {shows} in OpenStreetMap, read on {found['read_on']}. "
                       f"{'Underground' if under else 'Elevated'} station of the {here['network']} {line} line{'s' if ' and ' in line else ''}, "
                       f"run by {here['operator']} ({says}). "
                       f"The levels between the platform and the street are assumed, nobody mapped them, and so is "
                       f"{step:g} m from one level to the next. "
                       + (f"{len(entrances)} entrances are mapped at the street." if entrances else "No entrance is mapped.")),
            "confidence": "UNVERIFIED", "validation_status": "NOT_ASSESSED", "data_label": "UNVERIFIED",
            "is_underground": under,
            "prototype_3d_id": f"3D-IN-{here['code']}-MET-{number:05d}",
            "provenance": {"source_dataset": "OpenStreetMap, ODbL 1.0", "crs": "EPSG:4326", "status": "UNVERIFIED"},
            "floors": [{"floor_id": f"{station['id']}-L{k:+03d}", "level_index": k, "label": label_of(k, read),
                        "z_min": round(ground + k * step, 1), "z_max": round(ground + (k + 1) * step, 1),
                        "rid": format_rid(parcel, seq, "L", f"{number:03d}{place:02d}"),
                        "level_basis": "read from OpenStreetMap" if k in read else "assumed",
                        "confidence": "UNVERIFIED", "status": "NOT_ASSESSED"} for place, k in enumerate(levels)],
            "parent_ulpin": parcel, "bld_seq": seq, "canonical_rid": format_rid(parcel, seq, cls, "00001"), "cls": cls,
            "use": "metro",
            "network": here["network"], "line": line, "structure": station["structure"],
            "platform_levels": read,
            "entrances": len(entrances),
            "plate": plate(ring, lon, lat),
            "footprint": ring,
            "footprint_source": {"dataset": "OpenStreetMap", "osm": station["osm"], "attribution": found["licence"]},
        })
    return {"buildings": buildings}


def long_side(shape: Polygon) -> Tuple[float, float, float]:
    """(length, width, bearing) of the smallest rectangle around a shape. The bearing is of the long side, clockwise from north."""
    a, b, c = list(shape.minimum_rotated_rectangle.exterior.coords)[:3]
    (far, p, q), (near, *_) = sorted(((math.dist(a, b), a, b), (math.dist(b, c), b, c)), reverse=True)
    return far, near, math.degrees(math.atan2(q[0] - p[0], q[1] - p[1])) % 180


def frame_of(shapes: List[Polygon], turn: float) -> Tuple[Dict[str, float], Tuple[float, float]]:
    """A plate that holds every shape, turned so that `turn` runs along x, and the point its corner sits on."""
    a = math.radians(turn)
    flat = [(x * math.sin(a) + y * math.cos(a), x * math.cos(a) - y * math.sin(a)) for s in shapes for x, y in s.exterior.coords]
    along, across = [p[0] for p in flat], [p[1] for p in flat]
    return ({"w": round(max(along) - min(along), 2), "d": round(max(across) - min(across), 2), "bearing": round(turn, 1)},
            (min(along), min(across)))


def box_in(shape: Polygon, turn: float, corner: Tuple[float, float]) -> Dict[str, float]:
    """A shape as a rectangle on that plate: x along the long side, z across it, both from the corner, in metres."""
    a = math.radians(turn)
    flat = [(x * math.sin(a) + y * math.cos(a), x * math.cos(a) - y * math.sin(a)) for x, y in shape.exterior.coords]
    along, across = [p[0] for p in flat], [p[1] for p in flat]
    return {"x": round(min(along) - corner[0], 2), "z": round(min(across) - corner[1], 2),
            "w": round(max(along) - min(along), 2), "d": round(max(across) - min(across), 2)}


@lru_cache(maxsize=4)
def plans(city: str) -> Dict[str, Dict[str, Any]]:
    """The one plan of a station nobody had to invent: its platforms, as OpenStreetMap drew them.

    The plate of such a plan is turned to lie along the platforms, not along the hall above them, because the platforms are what the
    station is built around. It is the smallest rectangle that holds the hall and every platform, so nothing sticks out of the floor.

    Keyed by building, then by the level as the views count it, which for a structure wholly underground is the place in the list of
    levels and not the level itself. A platform drawn as a line has no width and so no room; a level nobody mapped gets nothing, and
    the views go on saying that the rooms they show there are invented.
    """
    found, out = pieces(city), {}
    held: Dict[str, List[dict]] = {}
    for f in found["features"]:
        held.setdefault(f["properties"]["station"], []).append(f)

    for b in load(city)["buildings"]:
        name = b["name"].removesuffix(" metro station")
        lon, lat = b["lon"], b["lat"]
        drawn = [f for f in held.get(name, []) if f["properties"]["kind"] == "platform" and _ring(f)]
        if not drawn:
            continue
        shapes = {f["properties"]["osm"]: _metres(_ring(f), lon, lat) for f in drawn}
        turn = long_side(max(shapes.values(), key=lambda s: long_side(s)[0]))[2]
        size, corner = frame_of([_metres(b["footprint"], lon, lat), *shapes.values()], turn)

        levels: Dict[int, List[dict]] = {}
        crossways = []
        for place, floor in enumerate(b["floors"]):
            here = sorted((f for f in drawn if f["properties"]["level"] == floor["level_index"]),
                          key=lambda f: f["properties"]["osm"])
            if not here:
                continue
            askew = max(abs((long_side(shapes[f["properties"]["osm"]])[2] - turn + 90) % 180 - 90) for f in here)
            if askew > ASKEW:
                crossways.append(floor["level_index"])       # a rectangle can only be drawn square to the plate, and this one is not
                continue
            levels[place if b["is_underground"] else floor["level_index"]] = [
                {**box_in(shapes[f["properties"]["osm"]], turn, corner),
                 "label": f["properties"]["osm_tags"].get("name") or f["properties"]["osm_tags"].get("alt_name") or f"Platform {n}",
                 "type": "platform", "osm": f["properties"]["osm"]}
                for n, f in enumerate(here, 1)]
        if levels:
            count = sum(len(r) for r in levels.values())
            missed = (f" The platforms on {' and '.join(f'level {v:g}' for v in crossways)} run across the station and not along it, "
                      f"so a rectangle square to the floor would give them an area they do not have; "
                      f"{'that level keeps' if len(crossways) == 1 else 'those levels keep'} invented rooms."
                      if crossways else "")
            out[b["building_id"]] = {
                "kind": "plan",
                "source": f"{count} platforms as OpenStreetMap drew them, read on {found['read_on']}. Only the platforms are mapped, "
                          f"so every other level of this station still shows invented rooms." + missed,
                "plate": size,
                "levels": levels,
            }
    return out
