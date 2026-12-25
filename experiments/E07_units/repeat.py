"""E7, second part: is the result luck? The network is trained again from other random starts, and each one takes the test of E7.

    for s in 1 2 3 4; do python experiments/E07_units/train_network.py data/external/swiss_rooms.pkl FOLDER/$s --seed $s; done
    ULPIN_THREADS=1 python experiments/E07_units/repeat.py data/external/swiss_rooms.pkl FOLDER

Everything else stays as it was chosen for the first network: the trees, the share of the network and the optimiser. The network that the project uses
is the first one (seed 0), whatever the others reach.
"""
import argparse
import pickle
import statistics
import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save, split  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import PLANS, drawn_storeys, groups  # noqa: E402

from ulpin3d.delineation.grouping import group_rooms  # noqa: E402
from ulpin3d.delineation.scores import FOLDER as USED, blend, network_scores, network_share, tree_scores  # noqa: E402


def judge(item):
    """Flats of a storey, and for each kind of plan how many of them every network finds."""
    g, networks = item
    truth, share, found = groups(g.truth), network_share(), []
    for hide in PLANS.values():
        h = g.without(**hide)
        trees = tree_scores(h)
        found.append([len(truth & groups(group_rooms(h.n, h.pairs, *blend(network_scores(h, model=n), trees, share)))) for n in networks])
    return len(truth), found


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data")
    p.add_argument("folder", type=Path)
    a = p.parse_args()
    networks = {0: str(USED / "network")} | {int(f.parent.name): str(f.with_suffix("").resolve()) for f in sorted(a.folder.glob("*/network.onnx"))}
    if len(networks) < 3:
        sys.exit(f"needs at least two more networks in {a.folder}")
    tests = {"real homes": [g for site, _, _, g in pickle.load(open(a.data, "rb")) if split(site) == "test"],
             "invented tower storeys": [g for _, g in drawn_storeys()]}
    results = {}
    with Pool() as pool:
        for name, graphs in tests.items():
            done = pool.map(judge, [(g, list(networks.values())) for g in graphs], chunksize=8)
            flats = sum(n for n, _ in done)
            for k, plan in enumerate(PLANS):
                shares = [round(sum(f[k][j] for _, f in done) / flats, 4) for j in range(len(networks))]
                results.setdefault(name, {})[plan] = {"by_seed": dict(zip(map(str, networks), shares)), "lowest": min(shares), "highest": max(shares),
                                                      "mean": round(statistics.mean(shares), 4), "deviation": round(statistics.stdev(shares), 4)}
                print(name, plan, shares, flush=True)
    save("E07_repeat", {"experiment": "E07_repeat", "question": "How much does the result of M3 depend on the random start of the training?",
                        "data": "test homes and drawn storeys of E7", "networks": len(networks), "results": results})


if __name__ == "__main__":
    main()
