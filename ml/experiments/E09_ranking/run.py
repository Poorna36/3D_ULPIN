"""E9: does a learned ranking show examiners the real problems sooner than sorting by severity?

    python ml/experiments/E09_ranking/run.py

There are no real examiner decisions yet. Here a finding counts as confirmed when the simulated building really breaks the rule, so
this measures only whether learning could help, not that it does.
"""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from shapely.geometry import Polygon, box
from sklearn.metrics import average_precision_score

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save  # noqa: E402

from ulpin3d.evidence.sigma_propagation import PositionError  # noqa: E402
from ulpin3d.simulation.sensor_sim import survey_levels, survey_outline  # noqa: E402
from ulpin3d.validation.t3_reconciliation import T3ReconciliationValidator as T3  # noqa: E402
from ulpin3d.validation.triage import FindingRanker  # noqa: E402

HOUSE = np.array([(0, 0), (14, 0), (14, 9), (8, 9), (8, 12), (0, 12)], float)


def building(seed):
    """All findings of one building with random defects and a random survey, each with the truth behind it."""
    rng = np.random.default_rng(seed)
    s = float(rng.choice([0.02, 0.05, 0.1, 0.3]))
    e, out = PositionError(s, s, s / 2, s / 2, ""), []
    n = int(rng.integers(3, 20))
    plan = [(f"L{i}", 3.0 * i) for i in range(n)]
    change = np.where(rng.random(n - 1) < 0.1, rng.uniform(-0.6, 0.6, n - 1), 0.0)
    built = np.concatenate([[0.0], np.cumsum(3.0 + change)])
    seen, _ = survey_levels(built, s, s / 2, rng)
    for f in T3.match_levels(plan, seen, s, s / 2, building_rid=str(seed))[1]:
        if f.predicate == "T3_STOREY_HEIGHT":
            out.append((f, abs(change[int(f.rid_a.split("_L")[1]) - 1]) > 0.15))
    out_by, near_by = (float(rng.uniform(0.1, 0.8)) if rng.random() < 0.2 else 0.0 for _ in range(2))
    wall = HOUSE.copy()
    wall[1:3, 0] += out_by
    outline = Polygon(survey_outline(wall, e, rng))
    out.append((T3.check_outline(Polygon(HOUSE), outline, str(seed), e), out_by > 0.10))
    parcel = box(-3 + near_by, -6, 25, 25)
    for k, f in enumerate(T3.check_setback(outline, parcel, 3.0, str(seed), e)):
        side = min(f.magnitude, 99)
        out.append((f, near_by > 0 and side < 3.5 and f.magnitude == min(x.magnitude for x in T3.check_setback(outline, parcel, 3.0, "", e))))
    return out


def ranking(ranker, groups, k=10):
    """(average precision, share of real problems among the first k) over whole offices of 20 buildings."""
    ap, top = [], []
    for g in groups:
        findings, truth = [f for f, _ in g], np.array([t for _, t in g])
        score = ranker.scores(findings)
        ap.append(average_precision_score(truth, score))
        top.append(truth[np.argsort(-score, kind="stable")[:k]].mean())
    return np.array(ap), np.array(top)


def main():
    with Pool() as pool:
        train = pool.map(building, range(10_000, 10_100))
        offices = [[x for b in pool.map(building, range(20 * k, 20 * k + 20)) for x in b] for k in range(60)]
    base, rows = ranking(FindingRanker(), offices), {}
    rows["severity"] = {"average_precision": round(float(base[0].mean()), 4), "real_among_first_10": round(float(base[1].mean()), 4)}
    rng = np.random.default_rng(0)
    for n in (50, 200, 1000):
        decisions = [x for b in train for x in b]
        gains = []
        for _ in range(20):
            ranker = FindingRanker()
            sample = [decisions[i] for i in rng.permutation(len(decisions))[:n]]
            if ranker.learn(sample, at_least=n):
                gains.append(ranking(ranker, offices))
        ap, top = (np.mean([g[k] for g in gains], axis=0) for k in (0, 1))
        difference = ap - base[0]
        boot = [difference[rng.integers(0, len(difference), len(difference))].mean() for _ in range(1000)]
        rows[f"learned from {n} decisions"] = {"average_precision": round(float(ap.mean()), 4), "real_among_first_10": round(float(top.mean()), 4),
                                               "gain": round(float(difference.mean()), 4), "ci95": [round(float(v), 4) for v in np.percentile(boot, [2.5, 97.5])]}
    for k, v in rows.items():
        print(f"{k:30}", v)
    save("E09_ranking", {"question": "Does a learned ranking show the real problems sooner than sorting by severity?", "data": "simulated buildings; no real "
                         "examiner decisions exist", "offices": len(offices), "buildings_per_office": 20,
                         "findings": sum(len(o) for o in offices), "really_wrong": round(float(np.mean([t for o in offices for _, t in o])), 4), "results": rows})


if __name__ == "__main__":
    main()
