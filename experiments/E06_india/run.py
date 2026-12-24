"""E6: does the floor count from New York work in India, and how many local buildings does it need?

    python experiments/E06_india/run.py data/external/osm/india_heights.csv
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[1] / "E05_floors")]
from common import save, wilson  # noqa: E402
from data import india  # noqa: E402

from ulpin3d.reconstruction.floor_count import TOP, FloorCounter, by_storey_height  # noqa: E402

REPEATS = 300


def judge(counter, d):
    low, high, best = counter.ranges(d.height, d.area)
    y = d.floors.to_numpy()
    answers = counter.answers(low, high, d.height)
    inside = (low <= y) & (y <= high)
    return inside.mean(), answers.mean(), np.mean(np.minimum(best, TOP + 1) == np.minimum(y, TOP + 1)), inside[answers].mean() if answers.any() else np.nan


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data", type=Path)
    a = p.parse_args()
    d, everything = india(a.data), india(a.data, plausible_only=False)
    base, rng = FloorCounter.default(), np.random.default_rng(0)
    y = np.minimum(d.floors, TOP + 1)
    shortcut = {f"height / {s:g} m": round(float(np.mean(np.minimum(by_storey_height(d.height, s), TOP + 1) == y)), 4) for s in (3.0, 3.5)}
    hold, answer, exact, right = judge(base, d)
    k = int(round(hold * len(d)))
    rows = {"New York as it is": {"local_buildings": 0, "range_holds_truth": round(hold, 4), "ci95": [round(v, 4) for v in wilson(k, len(d))],
                                  "answers": round(answer, 4), "exact": round(exact, 4), "right_when_answering": round(right, 4)}}
    for n in (20, 50, 100, 200):
        got = []
        for _ in range(REPEATS):
            order = rng.permutation(len(d))
            local, rest = d.iloc[order[:n]], d.iloc[order[n:]]
            got.append(judge(base.adapt(local.height, local.area, local.floors, "India"), rest))
        m = np.nanmean(got, axis=0)
        rows[f"adapted with {n} local buildings"] = {
            "local_buildings": n, "range_holds_truth": round(m[0], 4), "spread_5_95": [round(v, 4) for v in np.percentile([g[0] for g in got], [5, 95])],
            "answers": round(m[1], 4), "exact": round(m[2], 4), "right_when_answering": round(m[3], 4) if m[1] > 0 else None}      # no answer, nothing to be right about
    for name, r in rows.items():
        print(f"{name:34}", r)
    print(shortcut, "| with implausible entries:", [round(float(v), 3) for v in judge(base, everything)])
    save("E06_india", {"question": "Does the floor count learned in New York hold in India?", "data_label": "PROXY",
                       "data": "Mumbai and Bengaluru buildings with height and floor count in OpenStreetMap (ODbL)",
                       "buildings": {"with both values": len(everything), "plausible": len(d)}, "median_storey_m": round(float(np.median(d.height / d.floors)), 2),
                       "promised_coverage": 0.95, "repeats": REPEATS, "exact_shortcuts": shortcut, "results": rows})


if __name__ == "__main__":
    main()
