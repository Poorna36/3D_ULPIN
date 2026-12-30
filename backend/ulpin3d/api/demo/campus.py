"""Demonstration records of a college campus: real outlines from OpenStreetMap, floor counts told by a person or estimated from the height.

A floor count is either told by somebody who knows the campus, or estimated from the height that Google measured from satellite pictures.
Every record says which of the two it is, and an estimate always comes with the range of floors that fit the height. A building the satellite could not measure gets no floors and no ID, only
its outline. frontend/src/mock/dsce_buildings.js holds the same data, written by backend/scripts/campus_records.py.
"""
import json
import math
from typing import Any, Dict, List, Optional, Tuple

import yaml
from shapely.geometry import Polygon

from ulpin3d.api.demo.cities import about, satellite
from ulpin3d.evidence.satellite_heights import BENGALURU, STOREY_M, Measured, floor_range, floors_from_height
from ulpin3d.identity.grammar import format_rid
from ulpin3d.paths import REFERENCE

CITY = "dsce"
OUTLINES, BLOCKS = REFERENCE / "dsce_campus_osm.geojson", REFERENCE / "dsce_blocks.yaml"
PARCEL = "INKABLRDSCE001"          # invented; 14 characters like a ULPIN
GROUND = 910.0                     # metres above sea level: Cesium World Terrain at the campus, converted with EGM96
FLOOR_NAMES = ("Ground Floor", "First Floor", "Second Floor", "Third Floor", "Fourth Floor", "Fifth Floor", "Sixth Floor", "Seventh Floor")


def _metres(ring: List[List[float]], lon: float, lat: float) -> Polygon:
    kx = 111_320 * math.cos(math.radians(lat))
    return Polygon([((x - lon) * kx, (y - lat) * 110_574) for x, y in ring])


def plate(ring: List[List[float]], lon: float, lat: float) -> Dict[str, float]:
    """The outline simplified to a rectangle of the same area. The 3D views build their floors on it.

    `bearing` is the direction of the long side, in degrees clockwise from north.
    """
    shape = _metres(ring, lon, lat)
    a, b, c = list(shape.minimum_rotated_rectangle.exterior.coords)[:3]
    sides = sorted(((math.dist(a, b), a, b), (math.dist(b, c), b, c)), reverse=True)
    (long, p, q), (short, *_) = sides
    shrink = math.sqrt(shape.area / (long * short))
    return {"w": round(long * shrink, 1), "d": round(short * shrink, 1), "bearing": round(math.degrees(math.atan2(q[0] - p[0], q[1] - p[1])) % 180, 1)}


def floors_of(block: Dict[str, Any], seen: Optional[Measured], told: Dict[str, Any], osm: str) -> Tuple[Optional[int], str, float, str]:
    """(floors, basis, metres per floor, a sentence that names the source of both numbers).

    The basis is `told` when a person gave the floor count, and `estimated` when it comes from the height. Floors are None when
    neither is to be had: nobody told us, and the satellite could not measure the building.
    """
    assumed, where = told["storey_height_m"], f"Outline: OpenStreetMap {osm}"
    if block.get("floors"):
        saw = f". Satellite, June 2023: about {about(seen.high)}" if seen else ""
        return block["floors"], "told", assumed, f"{where}. Floors: {told['source'].lower()}. Height: {assumed} m per floor, assumed{saw}"
    if seen is None:
        return None, "none", assumed, ""
    n, (fewest, most) = int(floors_from_height(seen.high)), floor_range(seen.high, BENGALURU)
    return n, "estimated", round(seen.high / n, 2), (
        f"{where}. Floors: about {n}, probably {fewest} to {most}, estimated, because nobody told us this block: {seen.high:g} m divided by "
        f"{STOREY_M} m per floor, usual in India. That alone is exactly right for only about 2 of 10 buildings; the range held the true number "
        f"for 88% of the buildings in Bengaluru it was tested on (experiment E12). Height: about {about(seen.high)}, estimated by Google from satellite "
        f"pictures of June 2023, and mostly a few metres too low (experiment E12)")


def load() -> Dict[str, Any]:
    """`buildings` with floors told or estimated, `outlines` of the rest, and the outline of the campus."""
    measured = satellite(CITY)
    campus = json.loads(OUTLINES.read_text(encoding="utf-8"))
    told = yaml.safe_load(BLOCKS.read_text(encoding="utf-8"))
    buildings, outlines = [], []
    for f in campus["features"]:
        p, ring = f["properties"], [[round(x, 7), round(y, 7)] for x, y in f["geometry"]["coordinates"][0][:-1]]
        middle = Polygon(ring).representative_point()
        lon, lat = round(middle.x, 6), round(middle.y, 6)
        block = told["blocks"].get(p["number"], {})
        name = block.get("name") or p["osm_tags"].get("name") or f"Block {p['number']}"
        seen = measured.get(str(p["number"]))
        n, basis, storey, source = floors_of(block, seen, told, p["osm"])
        if n is None:
            outlines.append({"number": p["number"], "osm": p["osm"], "name": name, "lat": lat, "lon": lon, "footprint": ring,
                             "height": seen.high if seen else None})
            continue
        ident = f"DSC-BLD-{p['number']:05d}"
        height = round(n * storey, 1)
        buildings.append({
            "building_id": ident, "name": name, "city": CITY, "lat": lat, "lon": lon,
            "ground_elevation": GROUND, "roof_elevation": GROUND + height, "height": height, "floor_count": n,
            "floors_basis": basis, "height_basis": "satellite" if basis == "estimated" else "assumed", **({"floors_range": list(floor_range(seen.high, BENGALURU))} if basis == "estimated" else {}),
            "source": source,
            "confidence": "UNVERIFIED", "validation_status": "NOT_ASSESSED", "data_label": "UNVERIFIED",
            "prototype_3d_id": f"3D-IN-DSC-{p['number']:05d}",
            "provenance": {"source_dataset": "OpenStreetMap, ODbL 1.0", "crs": "EPSG:4326", "status": "UNVERIFIED"},
            "floors": [{"floor_id": f"{ident}-F{k:02d}", "level_index": k, "label": FLOOR_NAMES[k] if k < len(FLOOR_NAMES) else f"Floor {k}",
                        "z_min": round(GROUND + k * storey, 1), "z_max": round(GROUND + (k + 1) * storey, 1),
                        "confidence": "UNVERIFIED", "status": "NOT_ASSESSED"} for k in range(n)],
            "parent_ulpin": PARCEL, "bld_seq": f"B{p['number']:04d}", "canonical_rid": format_rid(PARCEL, f"B{p['number']:04d}", "B", "00001"), "cls": "B",
            "use": block.get("use", "college"),
            "plate": plate(ring, lon, lat),
            "footprint": ring,
            "footprint_source": {"dataset": "OpenStreetMap", "osm": p["osm"], "attribution": campus["licence"]},
        })
    ground = campus["campus"]["geometry"]["coordinates"][0][:-1]
    parcel = {"parcel_id": "DSCE campus", "source_parcel_id": "outline from OpenStreetMap, not a land parcel", "country": "India", "city": CITY,
              "coordinates": [[round(x, 6), round(y, 6)] for x, y in ground], "elevation_reference": GROUND,
              "source": "Campus outline from OpenStreetMap, not a land parcel", "status": "NOT_ASSESSED", "data_provenance": "PROXY"}
    return {"buildings": buildings, "outlines": outlines, "parcels": [parcel]}
