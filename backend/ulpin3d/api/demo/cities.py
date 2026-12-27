"""Demonstration records of Bengaluru, Mumbai and Hyderabad: every outline and every number names its open source.

backend/data/reference/india_cities.yaml lists the buildings and explains the rules, backend/data/reference/<city>_osm.geojson holds their outlines.
frontend/src/mock/<city>_buildings.js holds the same records, written by backend/scripts/campus_records.py.
"""
import json
import re
from typing import Any, Dict, List, Optional, Tuple

import yaml
from shapely.geometry import Polygon

from ulpin3d.evidence.satellite_heights import Measured
from ulpin3d.identity.grammar import compute_check_symbol
from ulpin3d.paths import REFERENCE

LIST = REFERENCE / "india_cities.yaml"
OSM, WIKIPEDIA = "OpenStreetMap", "Wikipedia"


def listed() -> Dict[str, Any]:
    return yaml.safe_load(LIST.read_text(encoding="utf-8"))


def drawn(city: str) -> List[int]:
    """Numbers of all OpenStreetMap ways that our own buildings replace on the map."""
    features = json.loads((REFERENCE / f"{city}_osm.geojson").read_text(encoding="utf-8"))["features"]
    ways = [w for f in features if f["properties"]["kind"] == "building" for w in [f["properties"]["osm"], *f["properties"]["also_drawn"]]]
    return sorted({int(w.split("/")[1]) for w in ways})


def names() -> List[str]:
    return [name for name, city in listed().items() if isinstance(city, dict) and "buildings" in city]


def _number(text: Optional[str]) -> Optional[float]:
    found = re.match(r"\d+(\.\d+)?", text or "")
    return float(found.group()) if found else None


def _choose(what: str, unit: str, osm: Optional[float], wiki: Optional[float], entry: Dict[str, Any]) -> Tuple[Optional[float], str]:
    """The number to use, and a sentence that names its source and what the other source says."""
    first, second = (WIKIPEDIA, OSM) if osm is None or what in entry.get("take", []) else (OSM, WIKIPEDIA)
    value = {OSM: osm, WIKIPEDIA: wiki}
    if value[first] is None:
        return None, ""
    other = "" if value[second] is None else f"; {second}: {value[second]:g}{unit}"
    return value[first], f"{what.capitalize()}: {value[first]:g}{unit} ({first}{other})"


def about(metres: float) -> str:
    """Rounded like the site rounds it."""
    return f"{int(metres + 0.5)} m"


def satellite(city: str) -> Dict[str, Measured]:
    """What Google estimated for our buildings from satellite pictures of June 2023. Only what is clear."""
    file = json.loads((REFERENCE / f"{city}_heights.json").read_text(encoding="utf-8"))
    return {k: m for k, v in file["heights"].items() if (m := Measured(**v)).clear}


def _height(entry: Dict[str, Any], tags: Dict[str, str], floors: float, storey: float, seen: Optional[Measured]) -> Tuple[float, str, str]:
    """(metres, basis, sentence). The rules are at the top of the list. The basis is stated, satellite or assumed."""
    wiki = (entry.get("wp") or [None, None])[1]
    osm = entry.get("height") or _number(tags.get("height"))
    if entry.get("unfinished"):
        seen = None                              # it was not there yet, or lower than today
    saw = "" if seen is None else f"Satellite, June 2023: {'at least ' if seen.only_a_lower_limit else 'about '}{about(seen.high)}"
    if entry.get("stated"):
        value, who, _ = entry["stated"]
        text = f"Height: {value:g} m ({who})"
    else:
        value, text = _choose("height", " m", osm, wiki, entry)
    if value is not None and "satellite" not in entry.get("take", []):
        return value, "stated", ". ".join(filter(None, [text, saw]))
    if seen is not None and not seen.only_a_lower_limit:
        other = ", ".join(f"{who}: {v:g} m" for who, v in ((OSM, osm), (WIKIPEDIA, wiki)) if v is not None)
        metres = seen.middle if entry.get("satellite") == "middle" else seen.high
        return metres, "satellite", f"Height: about {about(metres)}, estimated by Google from satellite pictures of June 2023" + (f" ({other})" if other else "")
    height, lowest = round(floors * storey, 1), seen.high if seen else 0
    if lowest > height:
        return lowest, "assumed", f"Height: at least {about(lowest)}, estimated by Google from satellite pictures of June 2023; {storey} m per floor would give less"
    return height, "assumed", ". ".join(filter(None, [f"Height: {height:g} m, assumed with {storey} m per floor", saw]))


def load(city: str) -> Dict[str, List[dict]]:
    """`buildings` and `parcels`. The parcels are the outlines of real sites, not land parcels."""
    everything = listed()
    here, storeys, page, seen = everything[city], everything["storey_height_m"], everything["wikipedia"][city], satellite(city)
    file = json.loads((REFERENCE / f"{city}_osm.geojson").read_text(encoding="utf-8"))
    outlines = {f["properties"]["id"]: f for f in file["features"]}
    ground, buildings, sequence = here["ground_m"], [], here["first_new_sequence"]

    for entry in here["buildings"]:
        ident, feature = entry["id"], outlines[entry["id"]]
        tags = feature["properties"]["osm_tags"]
        ring = [[round(x, 7), round(y, 7)] for x, y, *_ in feature["geometry"]["coordinates"][0][:-1]]
        middle = Polygon(ring).representative_point()
        lon, lat = round(middle.x, 6), round(middle.y, 6)
        wiki = entry.get("wp") or [None, None]
        floors, floors_from = _choose("floors", "", _number(tags.get("building:levels")), wiki[0], entry)
        if not floors:
            raise ValueError(f"{ident} has no floor count in its sources")
        if entry.get("also"):
            count, who, _ = entry["also"]
            if "also" in entry.get("take", []):
                floors, floors_from = count, f"Floors: {count} ({who}; {floors_from[8:].replace(' (', ' in ', 1)}"
            else:
                floors_from = f"{floors_from[:-1]}; {who}: {count})"
        height, basis, height_from = _height(entry, tags, floors, storeys[entry["use"]], seen.get(ident))
        cited = f"Wikipedia: {entry.get('page') or page}" if entry.get("wp") else ""
        links = [{"who": entry[k][1], "url": entry[k][2]} for k in ("also", "stated") if entry.get(k)]
        why, state = entry.get("why", ""), entry.get("unfinished", "")
        moved = " (moved)" if entry.get("moved_m") else ""
        source = ". ".join(filter(None, [f"Outline: OpenStreetMap {entry['osm']}{moved}", floors_from, height_from, why[:1].upper() + why[1:],
                                         state and f"Not finished: {state}", cited]))

        n, step = int(floors), height / floors
        # The old buildings keep their number, which is also in their ID. New ones continue behind the numbers that were ever used.
        if entry.get("was"):
            number = _old_sequence(ident)
        else:
            number, sequence = sequence, sequence + 1
        parent = f"{here['parent']}-{number:06d}"
        rid = f"{parent[:14]}-B{number:04d}-B00001"
        buildings.append({
            "building_id": ident, "name": entry["name"], "city": city, "lat": lat, "lon": lon,
            "ground_elevation": ground, "roof_elevation": round(ground + height, 1), "height": height, "floor_count": n,
            "height_basis": basis, **({"unfinished": state} if state else {}),
            "source": source, **({"links": links} if links else {}), "confidence": "UNVERIFIED", "validation_status": "NOT_ASSESSED", "data_label": "UNVERIFIED",
            "prototype_3d_id": f"3D-IN-{here['code']}-{int(ident[-5:]):05d}",
            "provenance": {"source_dataset": "OpenStreetMap, ODbL 1.0", "crs": "EPSG:4326", "status": "UNVERIFIED"},
            "floors": [{"floor_id": f"{ident}-F{k:02d}", "level_index": k, "label": f"Floor {k}" if k else "Ground Floor",
                        "z_min": round(ground + k * step, 1), "z_max": round(ground + (k + 1) * step, 1),
                        "confidence": "UNVERIFIED", "status": "NOT_ASSESSED"} for k in range(n)],
            "parent_ulpin": parent, "canonical_rid": f"{rid}-{compute_check_symbol(rid.replace('-', ''))}", "cls": "B", "use": entry["use"],
            "footprint": ring,
            "footprint_source": {"dataset": OSM, "osm": entry["osm"], "attribution": file["licence"]},
        })

    parcels = [{
        "parcel_id": site["id"], "name": site["name"], "source_parcel_id": f"{site['name']}: site outline from OpenStreetMap, not a land parcel",
        "country": "India", "city": city,
        "coordinates": [[round(x, 6), round(y, 6)] for x, y, *_ in outlines[site["id"]]["geometry"]["coordinates"][0][:-1]],
        "elevation_reference": ground, "source": f"Site outline from OpenStreetMap {site['osm']}, not a land parcel",
        "status": "NOT_ASSESSED", "data_provenance": "PROXY",
    } for site in here["sites"]]
    return {"buildings": buildings, "parcels": parcels}


def _old_sequence(ident: str) -> int:
    """The number an old building has in its prototype ID. In Bengaluru two metro stations were counted between buildings 18 and 19."""
    number = int(ident[-5:])
    return number + 2 if ident.startswith("BLR") and number > 18 else number
