"""Learn how much a proposed flat can be trusted, from the validation homes. Writes ml/models/units/confidence.json.

    python ml/experiments/E07_units/fit_confidence.py ml/data/swiss_rooms.pkl
"""
import json
import pickle
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import split  # noqa: E402
from run import PLANS, groups  # noqa: E402

from ulpin3d.delineation.grouping import group_rooms  # noqa: E402
from ulpin3d.delineation.scores import FOLDER, flat_features, flat_scores, network_scores, tree_scores  # noqa: E402


def proposals(g):
    out = {}
    for model, score in (("trees", tree_scores), ("network", network_scores), ("both", flat_scores)):
        rows = []
        for hide in PLANS.values():
            h = g.without(**hide)
            same, common = score(h)
            label = group_rooms(h.n, h.pairs, same, common)
            truth = groups(g.truth)
            right = [frozenset(np.flatnonzero(label == k)) in truth for k in range(int(label.max(initial=-1)) + 1)]
            rows += [[*f, r] for f, r in zip(flat_features(h, label, same), right)]
        out[model] = rows
    return out


def main():
    from sklearn.linear_model import LogisticRegression
    homes = [g for s, _, _, g in pickle.load(open(sys.argv[1], "rb")) if split(s) == "validation"]
    with Pool() as pool:
        done = pool.map(proposals, homes, chunksize=8)
    result = {}
    for model in done[0]:
        d = np.array([row for o in done for row in o[model]], float)
        x, y = d[:, :-1], d[:, -1]
        mean, scale = x.mean(axis=0), x.std(axis=0) + 1e-9
        fit = LogisticRegression(max_iter=2000).fit((x - mean) / scale, y)
        p = fit.predict_proba((x - mean) / scale)[:, 1]
        result[model] = {"flats": len(y), "right": round(float(y.mean()), 4), "mean": mean.round(5).tolist(), "scale": scale.round(5).tolist(),
                         "weights": fit.coef_[0].round(5).tolist(), "intercept": round(float(fit.intercept_[0]), 5)}
        print(model, len(y), "flats,", f"{y.mean():.1%} right; right among the surest half {y[p >= np.median(p)].mean():.1%}")
    (FOLDER / "confidence.json").write_text(json.dumps(result, indent=1) + "\n")


if __name__ == "__main__":
    main()
