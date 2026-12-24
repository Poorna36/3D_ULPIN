"""E7: can flats be recovered from the rooms of a plan?

    python experiments/E07_units/run.py data/external/swiss_rooms.pkl [--limit N]

Test homes come from sites the models have never seen.
"""
import argparse
import pickle
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from sklearn.metrics import adjusted_rand_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import bootstrap, save, split  # noqa: E402

from ulpin3d.delineation.grouping import COMMON, components, group_rooms  # noqa: E402
from ulpin3d.delineation.rooms import PAIR_FEATURES  # noqa: E402
from ulpin3d.delineation.scores import ALWAYS_COMMON, tree_scores  # noqa: E402

PLANS = {"labels and doors": {}, "labels only": {"doors": True}, "doors only": {"labels": True}, "shapes only": {"labels": True, "doors": True}}
DOOR = PAIR_FEATURES.index("doors")


def join(g, linked):
    """Flats as groups of rooms joined by the chosen pairs; stairs and lifts stay common."""
    common = np.array([u in ALWAYS_COMMON for u in g.uses])
    keep = linked & ~common[g.pairs[:, 0]] & ~common[g.pairs[:, 1]] if len(g.pairs) else np.zeros(0, bool)
    return np.where(common, COMMON, components(g.n, g.pairs[keep]))


def every_neighbour(g):
    return join(g, np.ones(len(g.pairs), bool))


def old_h3(g):
    """What the project did until December 2026: join all rooms at most 5 cm apart that are not common."""
    return join(g, g.pair[:, 0] <= 0.05)


def doors_and_openings(g):
    return join(g, (np.nan_to_num(g.pair[:, DOOR]) > 0) | (g.pair[:, 0] <= 0.05))


def thin_walls(g, limit=0.18):
    """Rooms separated by a thin wall or joined by a door. The limit gave the best result on the training homes."""
    return join(g, (np.nan_to_num(g.pair[:, DOOR]) > 0) | (g.pair[:, 0] <= limit))


def scores_without_optimiser(g):
    same, common = tree_scores(g)
    label = components(g.n, g.pairs[same > 0.5]) if g.n else np.zeros(0, int)
    return np.where(common > 0.5, COMMON, label)


def trees_and_optimiser(g):
    return group_rooms(g.n, g.pairs, *tree_scores(g))


METHODS = {"every neighbour": every_neighbour, "H3 before this work": old_h3, "doors and openings": doors_and_openings,
           "thin walls and doors": thin_walls, "learned scores, no optimiser": scores_without_optimiser,
           "M3 Normal: trees + optimiser": trees_and_optimiser}


def groups(label):
    return {frozenset(np.flatnonzero(label == k)) for k in set(label.tolist()) - {COMMON}}


def judge(item):
    site, g, methods = item
    alone = np.where(g.truth == COMMON, 10_000 + np.arange(g.n), g.truth)
    out = {}
    for plan, hide in PLANS.items():
        h = g.without(**hide)
        for name in methods:
            start = time.perf_counter()
            label = METHODS[name](h)
            took = time.perf_counter() - start
            truth, found = groups(g.truth), groups(label)
            out[plan, name] = (len(truth), len(truth & found), len(found), adjusted_rand_score(
                alone, np.where(label == COMMON, 10_000 + np.arange(g.n), label)), took)
    return site, g.n, out


def evaluate(graphs, methods, pool):
    done = pool.map(judge, [(s, g, methods) for s, g in graphs], chunksize=16)
    sites = np.array([s for s, *_ in done])
    table = {}
    for plan in PLANS:
        for name in methods:
            v = np.array([o[plan, name] for *_, o in done])
            share = lambda i: float(v[i, 1].sum() / v[i, 0].sum())  # noqa: E731
            table.setdefault(plan, {})[name] = {
                "flats_recovered": round(share(np.arange(len(v))), 4), "ci95": [round(c, 4) for c in bootstrap(sites, share)],
                "flats_proposed": int(v[:, 2].sum()), "storeys_all_right": round(float(np.mean((v[:, 0] == v[:, 1]) & (v[:, 2] == v[:, 0]))), 4),
                "rand_index": round(float(v[:, 3].mean()), 4), "ms_per_storey": round(float(v[:, 4].mean() * 1000), 2)}
    return table, sites


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data")
    p.add_argument("--limit", type=int, help="use only the first N test storeys")
    a = p.parse_args()
    data = [(s, g) for s, _, _, g in pickle.load(open(a.data, "rb")) if split(s) == "test"][:a.limit]
    with Pool() as pool:
        table, sites = evaluate(data, list(METHODS), pool)
    flats = sum(int(g.truth.max()) + 1 for _, g in data)
    print(f"{len(data)} storeys, {flats} flats, {len(set(sites))} sites")
    for plan, rows in table.items():
        print(f"\n{plan}")
        for name, r in rows.items():
            print(f"  {name:32} flats {r['flats_recovered']:.1%} [{r['ci95'][0]:.1%}, {r['ci95'][1]:.1%}]  storeys {r['storeys_all_right']:.1%}"
                  f"  Rand {r['rand_index']:.3f}  {r['ms_per_storey']:.1f} ms")
    if not a.limit:
        save("E07_units", {"question": "Can flats be recovered from the rooms of a plan?", "data": "Swiss Dwellings v3.0.0, CC BY 4.0, "
                           "test sites only", "storeys": len(data), "flats": flats, "sites": len(set(sites)), "results": table}, "normal")


if __name__ == "__main__":
    main()
