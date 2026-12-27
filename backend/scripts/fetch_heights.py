#!/usr/bin/env python3
"""A second opinion on the heights of our Indian buildings: what Google estimated from satellite pictures of June 2023.

    python backend/scripts/fetch_heights.py                        # all places
    python backend/scripts/fetch_heights.py hyderabad dsce

Reads backend/data/reference/<place>_osm.geojson and writes <place>_heights.json next to it. Run it after fetch_city.py or fetch_campus.py,
and backend/scripts/campus_records.py afterwards. What these numbers can and cannot say: backend/ulpin3d/evidence/satellite_heights.py.
"""
import argparse
import json
import sys
from datetime import date

from fetch_campus import ROOT
from shapely.geometry import shape

sys.path.insert(0, str(ROOT / "backend"))
from ulpin3d.evidence.satellite_heights import CREDIT, YEAR, HeightMap, tiles_at  # noqa: E402

REFERENCE = ROOT / "backend" / "data" / "reference"
CELLS = {"hyderabad": "3bcb", "bengaluru": "3bae", "mumbai": "3be7", "dsce": "3bae"}          # start of the S2 cell name of each place


def outlines(place: str) -> dict:
    path = REFERENCE / ("dsce_campus_osm.geojson" if place == "dsce" else f"{place}_osm.geojson")
    features = json.loads(path.read_text(encoding="utf-8"))["features"]
    return {str(p.get("id") or p["number"]): shape(f["geometry"])
            for f in features if (p := f["properties"]).get("kind", "building") == "building"}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("place", nargs="*", metavar="PLACE", help=", ".join(CELLS))
    for place in ap.parse_args().place or CELLS:
        if place not in CELLS:
            sys.exit(f"{place} is not one of {', '.join(CELLS)}")
        shapes = outlines(place)
        sheets = tiles_at({k: s.centroid.coords[0] for k, s in shapes.items()}, CELLS[place])
        maps = {s: HeightMap(s) for s in sorted({s for found in sheets.values() for s in found})}
        heights = {}
        for ident, outline in shapes.items():
            seen = [m for s in sheets[ident] if (m := maps[s].at(outline))]
            if seen:
                heights[ident] = max(seen, key=lambda m: m.presence).__dict__
        out = REFERENCE / f"{place}_heights.json"
        head = {"source": CREDIT, "link": "https://sites.research.google/gr/open-buildings/temporal/", "seen_in": f"June {YEAR}",
                "read_on": date.today().isoformat(), "sheets": list(maps),
                "meaning": "middle: median inside the outline, high: 90% are lower, both in metres above the ground; presence: how sure the model is"}
        rows = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v)}" for k, v in heights.items())
        out.write_text(json.dumps(head, indent=1)[:-2] + ',\n "heights": {\n' + rows + "\n }\n}\n", encoding="utf-8")
        json.loads(out.read_text(encoding="utf-8"))
        print(f"{place}: {len(heights)} of {len(shapes)} buildings -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
