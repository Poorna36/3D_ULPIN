#!/usr/bin/env python3
"""Write the site's copy of the records that come from open data: the campus and the three Indian cities.

    python backend/scripts/campus_records.py          after a change of backend/data/reference/dsce_blocks.yaml or india_cities.yaml
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))
from ulpin3d.api.demo import campus, cities, metro, plans  # noqa: E402
from ulpin3d.api.demo.store import BUILDINGS_DB, PARCELS_DB  # noqa: E402

MOCK = ROOT / "frontend" / "src" / "mock"
OUT = MOCK / "dsce_buildings.js"
SITES = MOCK / "india_sites.js"
ROOMS = MOCK / "known_rooms.js"


def text() -> str:
    d = campus.load()
    dump = {k: json.dumps(v, indent=1, ensure_ascii=False) for k, v in d.items()}
    return f"""// A college campus. Written by backend/scripts/campus_records.py; do not edit. Same content as backend/ulpin3d/api/demo/campus.py.
// Outlines: (c) OpenStreetMap contributors, ODbL 1.0. `floors_basis` says whether a person told us the floors, and their height is then
// assumed, or whether both come from the height Google measured from satellite pictures of June 2023 (Open Buildings 2.5D Temporal,
// CC BY 4.0), divided by 3.52 m per floor. `floors_range` then holds the fewest and the most floors that fit that height.

// Buildings nobody told us about and the satellite could not measure either, because they are too small or the estimate is not clear.
// They have an outline and nothing else: no height, no floors and no ID.
export const OUTLINES = {dump["outlines"]};

// Every building of the campus in OpenStreetMap, so that the map layer of the neighbourhood can leave them out.
export const OSM_WAYS = {json.dumps(sorted(int(x["osm"].split("/")[1]) for x in d["outlines"] + [b["footprint_source"] for b in d["buildings"]]))};

export const PARCELS = {dump["parcels"]};

const dsceBuildings = {dump["buildings"]};

export default dsceBuildings;
"""


def city_text(city: str) -> str:
    """Loaded only when somebody opens the city. One line for each floor, because there are more than a thousand."""
    records = json.dumps(BUILDINGS_DB[city], indent=1, ensure_ascii=False)
    for pattern in (r'\{\s+("floor_id".*?)\s+\}', r'\[\s+(-?[\d.]+,)\s+(-?[\d.]+)\s+\]'):
        records = re.sub(pattern, lambda m: ("{ %s }" if len(m.groups()) == 1 else "[%s]") % re.sub(r"\s*\n\s*", " ", " ".join(m.groups())), records, flags=re.S)
    return f"""// {city.capitalize()}. Written by backend/scripts/campus_records.py; do not edit. Same content as backend/ulpin3d/api/demo/cities.py.
// Outlines: (c) OpenStreetMap contributors, ODbL 1.0. Some heights: Google Open Buildings 2.5D Temporal, CC BY 4.0. Every record names the
// source of its floors and height.

const {city}Buildings = {records};

export default {city}Buildings;
"""


def sites_text() -> str:
    """Loaded with the site, so it is small."""
    parcels = {city: PARCELS_DB[city] for city in cities.names()}
    ways = {city: sorted(set(cities.drawn(city)) | set(metro.drawn(city) if city in metro.names() else []))
            for city in cities.names()}
    return f"""// Written by backend/scripts/campus_records.py; do not edit.
// Outlines of real sites, not land parcels: (c) OpenStreetMap contributors, ODbL 1.0.
export const SITES = {json.dumps(parcels, ensure_ascii=False)};

// The buildings we draw ourselves and their pieces, so that the map layer of the neighbourhood can leave them out.
export const DRAWN_WAYS = {json.dumps(ways)};
"""


def rooms_text() -> str:
    """Every room on this site that nobody invented: see backend/ulpin3d/api/demo/plans.py. Loaded with the site, so it is small."""
    return f"""// The rooms of this site that nobody invented. Written by backend/scripts/campus_records.py; do not edit.
// Plans people wrote down in backend/data/reference/known_rooms.yaml, and the platforms of the metro stations as OpenStreetMap drew
// them, (c) OpenStreetMap contributors, ODbL 1.0. frontend/src/data/knownRooms.js puts them where the views look for a plan.
// A building that is not here has invented rooms, and the views say so on the screen.

const knownRooms = {json.dumps(plans.known(), indent=1, ensure_ascii=False)};

export default knownRooms;
"""


if __name__ == "__main__":
    OUT.write_text(text(), encoding="utf-8")
    ROOMS.write_text(rooms_text(), encoding="utf-8")
    found = plans.known()
    print(f"{sum(len(r) for p in found.values() for r in p['levels'].values())} rooms nobody invented, "
          f"in {len(found)} buildings -> {ROOMS.relative_to(ROOT)}")
    d = campus.load()
    print(f"{len(d['buildings'])} buildings with floors, {len(d['outlines'])} outlines -> {OUT.relative_to(ROOT)}")
    SITES.write_text(sites_text(), encoding="utf-8")
    for city in cities.names():
        (MOCK / f"{city}_buildings.js").write_text(city_text(city), encoding="utf-8")
        print(f"{city}: {len(BUILDINGS_DB[city])} records")
