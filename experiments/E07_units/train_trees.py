"""Train the Normal-mode models of M3: boosted trees that score pairs of rooms and find common areas.

    python experiments/E07_units/train_trees.py data/external/swiss_rooms.pkl models/units
"""
import argparse
import json
import pickle
import sys
from pathlib import Path

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import average_precision_score, brier_score_loss

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import split  # noqa: E402

from ulpin3d.delineation.rooms import EDGE_FEATURES  # noqa: E402

PLANS = {"labels and doors": {}, "labels only": {"doors": True}, "doors only": {"labels": True}, "shapes only": {"labels": True, "doors": True}}


def same_flat(g):
    a, b = g.truth[g.pairs[:, 0]], g.truth[g.pairs[:, 1]]
    return (a == b) & (a >= 0)


def table(graphs, column):
    """Every storey as each kind of plan would show it, so one model works for good and poor plans."""
    x, y = [], []
    for g in graphs:
        for hide in PLANS.values():
            h = g.without(**hide)
            x.append(getattr(h, column))
            y.append(same_flat(g) if column == "edge" else g.truth < 0)
    return np.vstack(x), np.concatenate(y)


def to_onnx(model, features, path):
    from skl2onnx import to_onnx as convert
    from skl2onnx.common.data_types import FloatTensorType
    path.write_bytes(convert(model, initial_types=[("x", FloatTensorType([None, features]))], options={"zipmap": False},
                             target_opset=17).SerializeToString())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("data")
    p.add_argument("target")
    a = p.parse_args()
    data = pickle.load(open(a.data, "rb"))
    parts = {"train": [], "validation": [], "test": []}
    for site, _, _, g in data:
        parts[split(site)].append(g)
    target = Path(a.target)
    target.mkdir(parents=True, exist_ok=True)
    report = {"storeys": {k: len(v) for k, v in parts.items()}}
    for column, name in (("edge", "same_flat"), ("context", "common_area")):
        x, y = table(parts["train"], column)
        xv, yv = table(parts["validation"], column)
        model = HistGradientBoostingClassifier(max_iter=400, learning_rate=0.1, max_leaf_nodes=31, min_samples_leaf=100,
                                               l2_regularization=1.0, early_stopping=False, random_state=0)
        model.fit(x, y)
        q = model.predict_proba(xv)[:, 1]
        report[name] = {"rows": len(x), "features": x.shape[1], "validation_average_precision": round(float(average_precision_score(yv, q)), 4),
                        "validation_brier": round(float(brier_score_loss(yv, q)), 4)}
        to_onnx(model, x.shape[1], target / f"trees_{name}.onnx")
        print(name, report[name])
    report["edge_features"] = list(EDGE_FEATURES)
    (target / "trees_training.json").write_text(json.dumps(report, indent=1) + "\n")


if __name__ == "__main__":
    main()
