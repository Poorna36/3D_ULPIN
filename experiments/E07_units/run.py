"""E7: can flats be recovered from the rooms of a plan?

    ULPIN_THREADS=1 python experiments/E07_units/run.py data/external/swiss_rooms.pkl [--limit N]

Test homes come from sites the models have never seen. The rule based on wall thickness gets its limit from the
validation homes, so that it is compared at its best.
"""
import argparse
import json
import pickle
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from sklearn.metrics import adjusted_rand_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import bootstrap, save, split  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from drawn import storey  # noqa: E402

from ulpin3d.delineation.grouping import COMMON, components, group_rooms  # noqa: E402
from ulpin3d.delineation.rooms import NODE_FEATURES, PAIR_FEATURES, build_graph, room_use  # noqa: E402
from ulpin3d.delineation.scores import ALWAYS_COMMON, confidence, flat_scores, network_scores, network_share, tree_scores  # noqa: E402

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


def thin_walls(g, limit=None):
    """Rooms separated by a thin wall or joined by a door."""
    doors = np.nan_to_num(g.pair[:, DOOR]) > 0
    return join(g, doors | (g.pair[:, 0] <= (LIMIT[bool(doors.any())] if limit is None else limit)))


def without_optimiser(score):
    def method(g):
        same, common = score(g)
        label = components(g.n, g.pairs[same > 0.5]) if g.n else np.zeros(0, int)
        return np.where(common > 0.5, COMMON, label)
    return method


def with_optimiser(score):
    return lambda g: group_rooms(g.n, g.pairs, *score(g))


def plain_network(g):
    """The same network, trained on the Swiss plans as they are and not on varied versions of them."""
    return network_scores(g, model="network_plain")


SIMPLE = {"every neighbour": every_neighbour, "H3 before this work": old_h3, "doors and openings": doors_and_openings,
          "thin walls and doors": thin_walls}
METHODS = {**SIMPLE, "trees + optimiser": with_optimiser(tree_scores), "network, Swiss plans only + optimiser": with_optimiser(plain_network),
           "network + optimiser": with_optimiser(network_scores),
           "both models": without_optimiser(flat_scores), "M3: both models + optimiser": with_optimiser(flat_scores)}
M3 = "M3: both models + optimiser"
MODEL = {"trees + optimiser": ("trees", tree_scores), "network + optimiser": ("network", network_scores), M3: ("both", flat_scores)}
SIZES = {"1 flat": (1, 1), "2 to 4 flats": (2, 4), "5 to 9 flats": (5, 9), "10 or more flats": (10, 10**6)}
LIMIT = {True: 0.18, False: 0.18}        # wall thickness in metres for plans with and without doors; set by tune()


def groups(label):
    return {frozenset(np.flatnonzero(label == k)) for k in set(label.tolist()) - {COMMON}}


def judge(item):
    site, g, methods, limits = item
    LIMIT.update(limits)
    alone = np.where(g.truth == COMMON, 10_000 + np.arange(g.n), g.truth)
    truth, out, sure = groups(g.truth), {}, []
    for plan, hide in PLANS.items():
        h = g.without(**hide)
        for name in methods:
            start = time.perf_counter()
            label = METHODS[name](h)
            took = time.perf_counter() - start
            found = groups(label)
            out[plan, name] = (len(truth), len(truth & found), len(found), adjusted_rand_score(
                alone, np.where(label == COMMON, 10_000 + np.arange(g.n), label)), took)
            if name in MODEL:
                model, score = MODEL[name]
                for k, c in enumerate(confidence(h, label, score(h)[0], model)):
                    if c is not None:
                        sure.append((name, c, frozenset(np.flatnonzero(label == k)) in truth))
    return site, out, sure


def tune_one(g):
    """Flats found on a validation storey for each limit, with and without doors."""
    truth = groups(g.truth)
    return [[len(truth & groups(thin_walls(h, limit))) for limit in CANDIDATES] for h in (g, g.without(doors=True))]


CANDIDATES = [round(0.06 + 0.02 * k, 2) for k in range(18)]


def tune(graphs, pool):
    found = np.array(pool.map(tune_one, graphs, chunksize=16)).sum(axis=0)
    return {True: CANDIDATES[int(found[0].argmax())], False: CANDIDATES[int(found[1].argmax())]}


def evaluate(graphs, methods, limits, pool):
    done = pool.map(judge, [(s, g, methods, limits) for s, g in graphs], chunksize=8)
    sites = np.array([s for s, *_ in done])
    table, values = {}, {}
    for plan in PLANS:
        for name in methods:
            v = values[plan, name] = np.array([o[plan, name] for _, o, _ in done])
            share = lambda i, v=v: float(v[i, 1].sum() / v[i, 0].sum())  # noqa: E731
            table.setdefault(plan, {})[name] = {
                "flats_recovered": round(share(np.arange(len(v))), 4), "ci95": [round(c, 4) for c in bootstrap(sites, share)],
                "flats_proposed": int(v[:, 2].sum()), "storeys_all_right": round(float(np.mean((v[:, 0] == v[:, 1]) & (v[:, 2] == v[:, 0]))), 4),
                "rand_index": round(float(v[:, 3].mean()), 4), "ms_per_storey": round(float(v[:, 4].mean() * 1000), 2)}
    # Differences on the same homes are more exact than the two intervals suggest.
    pairs = {}
    for plan in PLANS:
        simple = max(SIMPLE, key=lambda n: table[plan][n]["flats_recovered"])
        for a, b in ((M3, simple), (M3, "trees + optimiser"), (M3, "network + optimiser"), (M3, "both models")):
            x, y = values[plan, a], values[plan, b]
            gain = lambda i, x=x, y=y: float((x[i, 1].sum() - y[i, 1].sum()) / x[i, 0].sum())  # noqa: E731
            pairs.setdefault(plan, []).append({"method": a, "against": b, "gain": round(gain(np.arange(len(x))), 4),
                                               "ci95": [round(c, 4) for c in bootstrap(sites, gain)]})
    sizes = {}
    for plan in PLANS:
        for size, (low, high) in SIZES.items():
            v = values[plan, M3]
            i = (v[:, 0] >= low) & (v[:, 0] <= high)
            sizes.setdefault(plan, {})[size] = {"storeys": int(i.sum()), "flats": int(v[i, 0].sum()),
                                                "flats_recovered": round(float(v[i, 1].sum() / v[i, 0].sum()), 4)}
    trust = {}
    for name in MODEL:
        c = np.array([(p, r) for _, _, s in done for m, p, r in s if m == name], float)
        bins = np.clip((c[:, 0] * 10).astype(int), 0, 9)
        trust[name] = {"brier": round(float(np.mean((c[:, 0] - c[:, 1]) ** 2)), 4), "bins": [
            {"claimed": round(float(c[bins == k, 0].mean()), 3), "right": round(float(c[bins == k, 1].mean()), 3), "flats": int(np.sum(bins == k))}
            for k in range(10) if np.any(bins == k)]}
    return table, pairs, sizes, trust, sites


def walls(graphs):
    """Median distance between neighbouring rooms, in metres: the wall between them."""
    apart = {True: [], False: []}
    for g in graphs:
        a, b = g.truth[g.pairs[:, 0]], g.truth[g.pairs[:, 1]]
        for same in apart:
            apart[same].append(g.pair[(a >= 0) & (b >= 0) & ((a == b) == same), PAIR_FEATURES.index("wall_thickness")])
    return {"inside a flat": round(float(np.median(np.concatenate(apart[True]))), 3), "between flats": round(float(np.median(np.concatenate(apart[False]))), 3)}


def seen_before(everything):
    """Test storeys with the same list of room areas (to 0.1 m²) as a storey outside the test set."""
    areas = lambda g: tuple(sorted(np.round(g.node[:, NODE_FEATURES.index("area")], 1).tolist()))  # noqa: E731
    others = {areas(g) for s, _, _, g in everything if split(s) != "test"}
    return sum(areas(g) in others for s, _, _, g in everything if split(s) == "test")


def drawn_storeys(count=400, first=20_000):
    """Invented tower storeys (drawn.py) as room graphs. The number of the storey takes the place of the site.

    Storeys 0 to 399 showed that a network trained on unvaried plans fails, storeys from 10,000 helped to choose the share of the network. The
    test uses the ones from 20,000, which were first drawn when all choices had been made.
    """
    out = []
    for k in range(first, first + count):
        rooms, labels, doors, truth = storey(np.random.default_rng(k))
        g = build_graph(rooms, [room_use(name) for name in labels], doors)
        g.truth = truth
        out.append((k, g))
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("data")
    p.add_argument("--limit", type=int, help="use only the first N test storeys, and write no result")
    a = p.parse_args()
    everything = pickle.load(open(a.data, "rb"))
    data = [(s, g) for s, _, _, g in everything if split(s) == "test"][:a.limit]
    with Pool() as pool:
        limits = tune([g for s, _, _, g in everything if split(s) == "validation"][:a.limit], pool)
        table, pairs, sizes, trust, sites = evaluate(data, list(METHODS), limits, pool)
        invented, *_, sure, _ = evaluate(drawn_storeys(), list(METHODS), limits, pool)
    flats = sum(int(g.truth.max()) + 1 for _, g in data)
    print(f"{len(data)} storeys, {flats} flats, {len(set(sites))} sites; wall limits {limits}")
    for plan, rows in table.items():
        print(f"\n{plan}")
        for name, r in rows.items():
            print(f"  {name:34} flats {r['flats_recovered']:.1%} [{r['ci95'][0]:.1%}, {r['ci95'][1]:.1%}]  storeys {r['storeys_all_right']:.1%}"
                  f"  Rand {r['rand_index']:.3f}  {r['ms_per_storey']:.1f} ms")
        for d in pairs[plan]:
            print(f"    {d['method']} against {d['against']}: {d['gain']:+.1%} [{d['ci95'][0]:+.1%}, {d['ci95'][1]:+.1%}]")
    print("\ninvented tower storeys")
    for plan, rows in invented.items():
        print(f"  {plan:18}", {name: f"{r['flats_recovered']:.1%}" for name, r in rows.items()})
    print("\nM3 by number of flats on the storey")
    for plan, rows in sizes.items():
        print(f"  {plan:18}", {k: f"{v['flats_recovered']:.1%} of {v['flats']}" for k, v in rows.items()})
    for name, t in trust.items():
        print(name, "Brier", t["brier"], [(b["claimed"], b["right"]) for b in t["bins"]])
    if not a.limit:
        save("E07_units", {"question": "Can flats be recovered from the rooms of a plan?", "data": "Swiss Dwellings v3.0.0, CC BY 4.0, "
                           "test sites only", "storeys": len(data), "flats": flats, "sites": len(set(sites)),
                           "all_data": {"storeys": len(everything), "flats": sum(int(g.truth.max()) + 1 for *_, g in everything),
                                        "sites": len({s for s, *_ in everything}), "storeys_left_out": json.loads(Path(a.data).with_suffix(".json").read_text())},
                           "test_storeys_seen_before": seen_before(everything), "wall_thickness_m": walls(g for *_, g in everything),
                           "network_share": network_share(), "wall_limits_m": {"with doors": limits[True], "without doors": limits[False]}, "results": table,
                           "differences": pairs, "by_size": sizes, "confidence": trust,
                           "invented_storeys": {"label": "SYNTHETIC", "storeys": 400, "flats": sum(int(g.truth.max()) + 1 for _, g in drawn_storeys()),
                                                "results": invented, "confidence": sure}})


if __name__ == "__main__":
    main()
