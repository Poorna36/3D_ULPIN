"""Outlines of 3,000 real flats from Swiss Dwellings v3.0.0 (CC BY 4.0), for experiment E2.

    python experiments/E02_keys/prepare.py data/external/swiss-dwellings-v3.0.0.zip data/external/swiss_flats.pkl
"""
import pickle
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import shapely

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "E07_units")]
from prepare import NOT_ROOMS  # noqa: E402

from ulpin3d.delineation.units import flat_outline  # noqa: E402

rooms = {}
with zipfile.ZipFile(sys.argv[1]) as z, z.open("swiss-dwellings-v3.0.0/geometries.csv") as f:
    for d in pd.read_csv(f, chunksize=400_000, usecols=["apartment_id", "building_id", "floor_id", "entity_type", "entity_subtype", "geometry", "height"]):
        d = d[(d.entity_type == "area") & ~d.entity_subtype.isin(NOT_ROOMS)]
        for r in d.itertuples(index=False):
            rooms.setdefault((r.building_id, r.floor_id), []).append((r.apartment_id, r.geometry, r.height))
rng, out = np.random.default_rng(0), []
keys = sorted(rooms)
for k in rng.permutation(len(keys)):
    storey = rooms[keys[k]]
    shapes = shapely.from_wkt([g for _, g, _ in storey])
    flats = sorted({a for a, _, _ in storey if isinstance(a, str)})
    if not flats or not all(s.geom_type == "Polygon" and s.is_valid for s in shapes):
        continue
    flat = flats[int(rng.integers(len(flats)))]
    mine = [s for s, (a, _, _) in zip(shapes, storey) if a == flat]
    if len(mine) < 2:
        continue
    outline = flat_outline(mine, [s for s, (a, _, _) in zip(shapes, storey) if a != flat])
    if outline.is_valid and 15 < outline.area < 400 and not outline.interiors:
        out.append((np.array(outline.exterior.coords)[:-1], 2.6))
    if len(out) == 3000:
        break
pickle.dump(out, open(sys.argv[2], "wb"))
corners = [len(c) for c, _ in out]
print(len(out), "flats; corners per flat", np.percentile(corners, [10, 50, 90]).tolist())
