"""Buildings with a measured height and a known number of floors."""
from pathlib import Path

import numpy as np
import pandas as pd

FEET = 0.3048


def new_york(folder: Path) -> pd.DataFrame:
    """Lots with exactly one building: roof height and footprint from the building footprints, floors from PLUTO.

    PLUTO counts partial storeys as fractions (2.5). A partial storey is still a level, so fractions are rounded up.
    """
    f = pd.read_csv(folder / "footprints.csv", dtype={"base_bbl": str})
    f = f[(f.feature_code == 2100) & (f.height_roof > 0) & (f.shape_area > 0)]
    f = f[f.groupby("base_bbl").base_bbl.transform("size") == 1]
    p = pd.read_csv(folder / "pluto.csv")
    p = p[(p.numbldgs == 1) & (p.numfloors > 0)]
    p["base_bbl"] = p.bbl.astype(float).astype("int64").astype(str)
    d = f.merge(p, on="base_bbl")
    return pd.DataFrame({"height": d.height_roof * FEET, "area": d.shape_area * FEET ** 2, "floors": np.ceil(d.numfloors),
                         "block": d.base_bbl.str[:6]})


def india(path: Path, plausible_only: bool = True) -> pd.DataFrame:
    """Buildings in Mumbai and Bengaluru with a height and a floor count in OpenStreetMap (see ml/experiments/fetch.py).

    Volunteers entered them, so this is a stand-in for a survey. About one entry in four has fewer than 2 m or more than
    8 m per floor; these are mistakes of entry and are left out unless `plausible_only` is False.
    """
    d = pd.read_csv(path)
    ratio = d.height / d.floors
    return d[(ratio >= 2) & (ratio <= 8)].reset_index(drop=True) if plausible_only else d
