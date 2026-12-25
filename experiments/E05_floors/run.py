"""E5: how sure can a floor count from the outside be? Trains, calibrates and tests on New York.

    python experiments/E05_floors/run.py data/external/nyc [--train]
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import bootstrap, save, split  # noqa: E402
from data import new_york  # noqa: E402

from ulpin3d.reconstruction.floor_count import FOLDER, MISS, TOP, WIDEST, FloorCounter, as_class, by_storey_height, table  # noqa: E402

BLANK = FloorCounter((0.0,) * 3, (0,) * 3, (0.0, 0.0), "")


def train(d):
    from skl2onnx import to_onnx
    from skl2onnx.common.data_types import FloatTensorType
    from sklearn.ensemble import HistGradientBoostingClassifier
    FOLDER.mkdir(parents=True, exist_ok=True)
    model = HistGradientBoostingClassifier(max_iter=60, learning_rate=0.15, max_leaf_nodes=31, min_samples_leaf=50, l2_regularization=1.0,
                                           early_stopping=False, random_state=0)
    model.fit(table(d.height, d.area), as_class(d.floors))
    assert list(model.classes_) == list(range(TOP + 1))
    (FOLDER / "floors.onnx").write_bytes(to_onnx(model, initial_types=[("x", FloatTensorType([None, 2]))], options={"zipmap": False},
                                                 target_opset=17).SerializeToString())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data", type=Path)
    p.add_argument("--train", action="store_true", help="fit the model and write its calibration")
    a = p.parse_args()
    d = new_york(a.data)
    part = d.block.map(split)            # whole city blocks, because neighbours are often built alike
    fit, calibrate, test = d[part == "train"], d[part == "validation"], d[part == "test"]
    if a.train:
        train(fit)
    counter = BLANK.recalibrate(calibrate.height, calibrate.area, calibrate.floors, f"New York, {len(calibrate)} buildings")
    if a.train:
        (FOLDER / "calibration.json").write_text(json.dumps(counter.to_dict() | {"storey_m": round(float(np.median(fit.height / fit.floors)), 3)}, indent=1) + "\n")

    height, y, blocks = test.height.to_numpy(), test.floors.to_numpy(), test.block.to_numpy()
    low, high, best = counter.ranges(height, test.area)
    typical = float(np.median(fit.height / fit.floors))
    guesses = {"height / 3 m": by_storey_height(height), f"height / {typical:.2f} m": by_storey_height(height, typical), "M4, most likely count": best}
    same = lambda v, i: np.minimum(v[i], TOP + 1) == np.minimum(y[i], TOP + 1)  # noqa: E731
    inside, answered = (low <= y) & (y <= high), counter.answers(low, high, height)
    rows = {}
    for name, chosen in (("all", y > 0), ("up to 5 floors", y <= 5), ("6 to 10 floors", (y > 5) & (y <= 10)), ("more than 10 floors", y > 10)):
        i = np.flatnonzero(chosen)
        rows[name] = {"buildings": len(i), "exact": {k: round(float(same(v, i).mean()), 4) for k, v in guesses.items()},
                      "range_holds_truth": round(float(inside[i].mean()), 4),
                      "ci95": [round(c, 4) for c in bootstrap(blocks[i], lambda k, i=i: float(inside[i][k].mean()), 300)],
                      "one_count_only": round(float((low[i] == high[i]).mean()), 4), "answers": round(float(answered[i].mean()), 4),
                      "right_when_answering": round(float(inside[i][answered[i]].mean()), 4) if answered[i].any() else None}
        print(name, json.dumps(rows[name]))
    save("E05_floors", {"question": "How sure can a floor count from height and footprint be?",
                        "data": "New York City building footprints and PLUTO, lots with one building",
                        "buildings": {"train": len(fit), "calibration": len(calibrate), "test": len(test), "all": len(d),
                                      "at_most_3_floors": round(float((d.floors <= 3).mean()), 4)}, "typical_storey_m": round(typical, 2),
                        "promised_coverage": 1 - MISS, "widest_answer": WIDEST, "calibration": counter.to_dict(), "results": rows})


if __name__ == "__main__":
    main()
