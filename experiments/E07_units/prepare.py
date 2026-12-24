"""Turn Swiss Dwellings v3.0.0 (CC BY 4.0, doi.org/10.5281/zenodo.7788422) into one room graph per storey.

    python experiments/E07_units/prepare.py data/external/swiss-dwellings-v3.0.0.zip data/external/swiss_rooms.pkl
"""
import argparse
import json
import pickle
import sys
import zipfile
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
import shapely

from ulpin3d.delineation.rooms import build_graph

USE = {"ROOM": "ROOM", "BEDROOM": "ROOM", "STUDIO": "ROOM", "OFFICE": "ROOM", "LIVING_ROOM": "LIVING", "LIVING_DINING": "LIVING",
       "DINING": "LIVING", "KITCHEN_DINING": "LIVING", "KITCHEN": "KITCHEN", "COMMON_KITCHEN": "KITCHEN", "BATHROOM": "BATH",
       "SANITARY_ROOMS": "BATH", "CORRIDOR": "CORRIDOR", "CORRIDORS_AND_HALLS": "CORRIDOR", "LOBBY": "CORRIDOR", "FOYER": "CORRIDOR",
       "BALCONY": "OUTDOOR", "LOGGIA": "OUTDOOR", "TERRACE": "OUTDOOR", "WINTERGARTEN": "OUTDOOR", "PATIO": "OUTDOOR", "GARDEN": "OUTDOOR",
       "STOREROOM": "STORE", "BASEMENT_COMPARTMENT": "STORE", "WASH_AND_DRY_ROOM": "STORE", "STAIRCASE": "STAIR", "ELEVATOR": "LIFT"}
NOT_ROOMS = {"SHAFT", "VOID", "LIGHTWELL", "OUTDOOR_VOID", "AIR", "TRANSPORT_SHAFT", "NOT_DEFINED"}


def storey(item):
    """(site, building, floor, graph) or the reason why this storey cannot be used."""
    (site, building, floor), rooms, doors = item
    shapes = shapely.from_wkt([r[2] for r in rooms])
    valid = shapely.is_valid(shapes) & (shapely.get_type_id(shapes) == 3) & (shapely.area(shapes) > 0.3)
    if not valid.all():
        return "a room is not a simple polygon"
    names = [r[0] if isinstance(r[0], str) else None for r in rooms]
    flats = {f: i for i, f in enumerate(sorted({n for n in names if n}))}
    if not flats:
        return "no flats on this storey"
    graph = build_graph(list(shapes), [USE.get(r[1], "OTHER") for r in rooms], shapely.from_wkt(doors) if doors else [])
    graph.truth = np.array([flats.get(n, -1) for n in names])
    return site, building, floor, graph


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source")
    p.add_argument("target")
    a = p.parse_args()
    rooms, doors = {}, {}
    with zipfile.ZipFile(a.source) as z, z.open("swiss-dwellings-v3.0.0/geometries.csv") as f:
        columns = ["apartment_id", "site_id", "building_id", "floor_id", "entity_type", "entity_subtype", "geometry"]
        for d in pd.read_csv(f, chunksize=400_000, usecols=columns):
            d = d[((d.entity_type == "area") & ~d.entity_subtype.isin(NOT_ROOMS)) | d.entity_subtype.isin(["DOOR", "ENTRANCE_DOOR"])]
            for row in d.itertuples(index=False):
                key = (row.site_id, row.building_id, row.floor_id)
                if row.entity_type == "area":
                    rooms.setdefault(key, []).append((row.apartment_id, row.entity_subtype, row.geometry))
                else:                                  # the kind of door is not kept: a plan does not mark entrance doors
                    doors.setdefault(key, []).append(row.geometry)
    with Pool() as pool:
        done = pool.map(storey, [(k, v, doors.get(k, [])) for k, v in sorted(rooms.items())], chunksize=50)
    good = [x for x in done if not isinstance(x, str)]
    with open(a.target, "wb") as f:
        pickle.dump(good, f)
    left_out = dict(Counter(x for x in done if isinstance(x, str)))
    Path(a.target).with_suffix(".json").write_text(json.dumps(left_out, indent=1))
    print(f"{len(good)} storeys, {sum(int(g.truth.max()) + 1 for *_, g in good)} flats, {sum(g.n for *_, g in good)} rooms",
          "| left out:", left_out, file=sys.stderr)


if __name__ == "__main__":
    main()
