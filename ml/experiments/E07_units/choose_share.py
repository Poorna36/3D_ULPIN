"""Choose how much the network counts against the trees in M3. Writes ml/models/units/blend.json.

    ULPIN_THREADS=1 python ml/experiments/E07_units/choose_share.py ml/data/swiss_rooms.pkl

The share is the best one on average over two kinds of validation storeys that no model was trained on: Swiss homes at validation sites, and invented
tower storeys drawn with other seeds than those of the test. The network alone is best at home, the trees alone lose less elsewhere.
"""
import json
import pickle
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import split  # noqa: E402
from run import PLANS, drawn_storeys, groups  # noqa: E402

from ulpin3d.delineation.grouping import group_rooms  # noqa: E402
from ulpin3d.delineation.scores import ALWAYS_COMMON, FOLDER, blend, network_scores, tree_scores  # noqa: E402

SHARES = [round(0.1 * k, 1) for k in range(11)]


def found(g):
    """Flats recovered for each kind of plan and each share."""
    truth, out = groups(g.truth), []
    for hide in PLANS.values():
        h = g.without(**hide)
        network, trees, sure = network_scores(h), tree_scores(h), [use in ALWAYS_COMMON for use in h.uses]
        row = []
        for share in SHARES:
            same, common = blend(network, trees, share)
            common[sure] = 1.0
            row.append(len(truth & groups(group_rooms(h.n, h.pairs, same, common))))
        out.append([*row, len(truth)])
    return np.array(out)


def main():
    swiss = [g for s, _, _, g in pickle.load(open(sys.argv[1], "rb")) if split(s) == "validation"]
    table = {}
    with Pool() as pool:
        for name, storeys in (("Swiss validation homes", swiss), ("invented storeys", [g for _, g in drawn_storeys(first=10_000)])):
            n = sum(pool.imap_unordered(found, storeys, chunksize=8))
            table[name] = (n[:, :-1] / n[:, -1:]).mean(axis=0).round(4).tolist()          # mean over the four kinds of plans
            print(f"{name:24}", dict(zip(SHARES, table[name])))
    mean = np.mean(list(table.values()), axis=0)
    best = SHARES[int(mean.argmax())]
    print("average                 ", dict(zip(SHARES, mean.round(4).tolist())), "-> share of the network:", best)
    (FOLDER / "blend.json").write_text(json.dumps({"network_share": best, "shares": SHARES, "flats_recovered": table}, indent=1) + "\n")


if __name__ == "__main__":
    main()
