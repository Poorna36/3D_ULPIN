#!/usr/bin/env python3
"""A sheet for somebody who knows the campus, so that they can replace the estimates with what is really there.

    python backend/scripts/campus_sheet.py              every block
    python backend/scripts/campus_sheet.py --missing    only the blocks nobody has told us about yet

OpenStreetMap knows the name of one building on this campus and the floors of none, so the rest are estimated from the height measured
from space. An estimate is the weakest record the site has. The sheet names each block by its number on the map, says where it stands and
how large and how high the satellite saw it, and prints the lines to paste into backend/data/reference/dsce_blocks.yaml.
"""
import argparse
import json
import pathlib
import sys

from shapely.geometry import Polygon

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "backend"))
from ulpin3d.api.demo import campus  # noqa: E402


def where(shape: Polygon, ground: Polygon) -> str:
    """Which part of the campus the block stands in, and how far it is from the western and northern edge, in metres."""
    west, south, east, north = ground.bounds
    middle = shape.representative_point()
    across, down = (middle.x - west) / (east - west), (north - middle.y) / (north - south)
    side = ("north", "middle", "south")[min(int(down * 3), 2)] + " " + ("west", "centre", "east")[min(int(across * 3), 2)]
    kx = 111_320 * 0.975                                      # metres per degree of longitude at this latitude
    return f"{side:<13} {round((middle.x - west) * kx):>4} m east, {round((north - middle.y) * 110_574):>4} m south"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--missing", action="store_true", help="leave out the blocks that were told")
    args = ap.parse_args()

    data, measured = campus.load(), campus.satellite(campus.CITY)
    ground = Polygon(json.loads(campus.OUTLINES.read_text(encoding="utf-8"))["campus"]["geometry"]["coordinates"][0])
    rows = [(int(b["building_id"][-5:]), b["name"], b["floor_count"], b["floors_basis"], b) for b in data["buildings"]]
    rows += [(o["number"], o["name"], None, "none", o) for o in data["outlines"]]

    print(f"{'blk':>3}  {'name':<22} {'floors':>6} {'from':<9} {'area m2':>7} {'height':>6}  where on the campus")
    wanted = []
    for number, name, floors, basis, record in sorted(rows):
        if args.missing and basis == "told":
            continue
        seen = measured.get(str(number))
        print(f"{number:>3}  {name:<22} {str(floors or '-'):>6} {basis:<9} {seen.area_m2 if seen else '-':>7} "
              f"{f'{seen.high:g} m' if seen else '-':>6}  {where(Polygon(record['footprint']), ground)}")
        if basis != "told":
            wanted.append(number)

    print(f"\n{len(wanted)} blocks are waiting for somebody who knows them. Paste into backend/data/reference/dsce_blocks.yaml, "
          "keep the lines you can fill, and delete the rest:\n")
    for number in wanted:
        print(f"  {number}: {{name: ?, floors: ?}}")


if __name__ == "__main__":
    main()
