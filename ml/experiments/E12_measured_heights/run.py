"""E12: what are Google's satellite heights worth in India, and do they help the floor counter?

    python ml/experiments/fetch.py satellite
    python ml/experiments/E12_measured_heights/run.py ml/data/osm/satellite_heights.csv

1. Heights: compared with the heights that volunteers entered in OpenStreetMap.
2. Storey heights by use, for buildings whose height nobody states.
3. Floor counter: tuned on two cities, tested on the third.
Volunteers are not surveyors, so a difference can be a mistake on either side.
"""
import argparse
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "E06_india")]
from common import save, wilson  # noqa: E402
from run import judge  # noqa: E402  (E6)

from ulpin3d.evidence.satellite_heights import CEILING_M, MIN_AREA_M2, MIN_PRESENCE  # noqa: E402
from ulpin3d.reconstruction.floor_count import FloorCounter  # noqa: E402

USES = {"homes": ("apartments", "residential", "house", "detached", "terrace", "dormitory"), "office": ("office", "commercial"), "hotel": ("hotel",)}
GROUPS = ((0, 15), (15, 30), (30, 60), (60, CEILING_M), (CEILING_M, 1000))


def number(text) -> float:
    found = re.match(r"\s*(\d+(\.\d+)?)", str(text))
    return float(found.group(1)) if found else float("nan")


def load(path):
    d = pd.read_csv(path, dtype={"floors": str, "height_tag": str})
    d["floors"], d["tag"] = d.floors.map(number), d.height_tag.map(number)
    d["use"] = "other"
    for use, words in USES.items():
        d.loc[d.building.isin(words), "use"] = use
    # Drawn before the satellite passed, so the building stood there. Large and certain enough to be measured.
    return d, d[(d.changed < "2023-06") & (d.area >= MIN_AREA_M2) & (d.presence >= MIN_PRESENCE) & (d.middle > 0)].reset_index(drop=True)


def heights(d):
    """Without entries whose own floor count does not fit, because a wrong entry says nothing about the satellite."""
    ratio = d.tag / d.floors
    t = d[(d.tag > 3) & ~((ratio < 2.5) | (ratio > 6))]
    rows = {}
    for low, high in GROUPS:
        g = t[(t.tag >= low) & (t.tag < high)]
        if len(g) < 5:
            continue
        rows[f"{low:g} to {high:g} m" if high < 1000 else f"from {low:g} m"] = {"buildings": len(g)} | {
            name: {"difference": round(float((g[name] - g.tag).median()), 1), "typical_error": round(float((g[name] - g.tag).abs().median()), 1),
                   "within_20_percent": round(float(((g[name] - g.tag).abs() <= 0.2 * g.tag).mean()), 3)} for name in ("middle", "high")}
    return rows


def storeys(d):
    """Median of height / floors. Only below the ceiling of the map, and only counts that fit the height at all."""
    rows = {}
    for use in (*USES, "all"):
        for low, high in ((4, 9), (10, 24), (4, 24)):
            g = d[(d.floors >= low) & (d.floors <= high) & (d.high < CEILING_M) & ((d.use == use) | (use == "all"))]
            r = g.high / g.floors
            r = r[(r >= 2) & (r <= 8)]
            if len(r) >= 15:
                rows[f"{use}, {low} to {high} floors"] = {"buildings": len(r), "median_m": round(float(r.median()), 2),
                                                         "middle_half": [round(float(v), 2) for v in np.percentile(r, [25, 75])]}
    return rows


def floors(d):
    g = d[d.floors.ge(1) & (d.high < CEILING_M)].copy()
    ratio = g.high / g.floors
    g = g[(ratio >= 2) & (ratio <= 8)].assign(height=g.high)
    base, rows = FloorCounter.default(), {}
    for city in sorted(g.city.unique()):
        test, train = g[g.city == city], g[g.city != city]
        for name, counter in (("as it is", base), ("tuned on the other two", base.adapt(train.height, train.area, train.floors, "India"))):
            hold, answers, exact, right = judge(counter, test)
            rows[f"{city}, {name}"] = {"buildings": len(test), "range_holds_truth": round(float(hold), 4),
                                       "ci95": [round(v, 4) for v in wilson(int(round(hold * len(test))), len(test))], "answers": round(float(answers), 4),
                                       "right_when_answering": round(float(right), 4) if answers > 0 else None, "exact": round(float(exact), 4)}
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data", type=Path)
    everything, d = load(p.parse_args().data)
    result = {"heights": heights(d), "storeys": storeys(d), "floors": floors(d)}
    for part, rows in result.items():
        print(part)
        for k, v in rows.items():
            print(f"  {k:36}", v)
    save("E12_measured_heights", {
        "question": "What are satellite heights worth in India, and do they help the floor counter?", "data_label": "PROXY",
        "data": "Google Open Buildings 2.5D Temporal, June 2023 (CC BY 4.0), and OpenStreetMap (ODbL) in Mumbai, Bengaluru and Hyderabad",
        "buildings": {"measured": len(everything), "clear and drawn before June 2023": len(d)}, "promised_coverage": 0.95, **result})


if __name__ == "__main__":
    main()
