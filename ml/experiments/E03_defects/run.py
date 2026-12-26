"""E3: which violations are found at which survey accuracy, and how often is a rule wrong?

    python ml/experiments/E03_defects/run.py

Every case has a known true violation. A simulated survey sees it with an error, and three rules judge the same survey:
  M1              the decision rule of this project (validation/decision.py), through the real checks
  fixed limits    what the code did until December 2026: a deviation counts as measured, whatever the survey error
  two sigma       what the documents described: pass within two standard errors, fail beyond three (at least 25 cm)
A rule is wrong when it passes a violation or fails a building that keeps the limit.
"""
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import trimesh
from shapely.geometry import Polygon, box

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save, wilson  # noqa: E402

from ulpin3d.evidence.sigma_propagation import PositionError  # noqa: E402
from ulpin3d.simulation.building_gen import generate_mz1_hero_tower  # noqa: E402
from ulpin3d.simulation.defect_injector import GENERATORS  # noqa: E402
from ulpin3d.simulation.sensor_sim import survey_levels, survey_outline  # noqa: E402
from ulpin3d.validation.decision import overall  # noqa: E402
from ulpin3d.validation.policy import limit  # noqa: E402
from ulpin3d.validation.t2_topology import T2TopologyValidator  # noqa: E402
from ulpin3d.validation.t3_reconciliation import T3ReconciliationValidator  # noqa: E402

REPEATS = 400
SIGMAS = (0.02, 0.05, 0.10, 0.50)
EXCESS = (-0.30, -0.10, 0.0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.50, 1.00, 2.00)     # true value beyond the limit, in metres
HOUSE = np.array([(0, 0), (14, 0), (14, 9), (8, 9), (8, 12), (0, 12)], float)
PLAN = [(f"L{i}", 3.0 * i) for i in range(12)]


def error(s):
    return PositionError(s, s, 0.0, 0.0, "")


def block(outline, z=(3.0, 5.6)):
    m = trimesh.creation.extrude_polygon(Polygon(outline), z[1] - z[0])
    m.apply_translation([0, 0, z[0]])
    return m


def overlap(true, s, rng):
    """Two flats measured by two surveys. A true value of -0.2 means a wall of 20 cm between them."""
    left, right = np.array([(0, 0), (10, 0), (10, 8), (0, 8)], float), np.array([(10 - true, 0), (20, 0), (20, 8), (10 - true, 8)], float)
    a, b = (block(survey_outline(o, error(s), rng)) for o in (left, right))
    f = T2TopologyValidator.check_no_overlap(a, b, "a", "b", error(s), error(s))
    return f.status, f.magnitude, s * 2 ** 0.5, 0.0


def setback(true, s, rng):
    parcel = box(0, 0, 40, 40)
    house = HOUSE + [3.0 - true, 10]
    found = T3ReconciliationValidator.check_setback(Polygon(survey_outline(house, error(s), rng)), parcel, 3.0, "b", error(s))
    west = min(found, key=lambda f: f.magnitude)
    return overall(f.status for f in found), 3.0 - west.magnitude, s, 0.0


def outline(true, s, rng):
    wall = HOUSE.copy()
    wall[1:3, 0] += true
    f = T3ReconciliationValidator.check_outline(Polygon(HOUSE), Polygon(survey_outline(wall, error(s), rng)), "b", error(s))
    return f.status, f.magnitude, s, limit("outline_m")


def storey_height(true, s, rng):
    built = [z + (true if i > 5 else 0.0) for i, (_, z) in enumerate(PLAN)]
    seen, _ = survey_levels(built, s, 0.0, rng)
    _, found = T3ReconciliationValidator.match_levels(PLAN, seen, s, 0.0)
    found = [f for f in found if f.predicate != "T3_BUILDING_OFFSET"]           # the whole building may sit higher; not the question here
    worst = max((abs(f.magnitude) for f in found if f.predicate in ("T3_STOREY_HEIGHT", "T3_EXTRA_LEVEL")), default=0.0)
    return overall(f.status for f in found), worst, s * 2 ** 0.5, limit("storey_height_m")


def extra_storey(true, s, rng):
    """Verdict on a building with one storey more than planned, or none when `true` is 0."""
    seen, _ = survey_levels([z for _, z in PLAN] + ([PLAN[-1][1] + true] if true else []), s, 0.0, rng)
    _, found = T3ReconciliationValidator.match_levels(PLAN, seen, s, 0.0)
    return overall(f.status for f in found if f.predicate in ("T3_EXTRA_LEVEL", "T3_STOREY_HEIGHT"))


CASES = {"two flats overlap": (overlap, "overlap_m"), "too close to the boundary": (setback, None), "wall outside the plan": (outline, "outline_m"),
         "storey too high": (storey_height, "storey_height_m")}


def fixed_limits(value, sigma, allowed):
    return "PASS" if value <= allowed else "FAIL"


def two_sigma(value, sigma, allowed):
    return "PASS" if value <= 2 * sigma else "FAIL" if value > max(3 * sigma, 0.25) else "UNVERIFIABLE"


def cell(job):
    name, sigma, excess, seed = job
    case, policy = CASES[name]
    allowed = limit(policy) if policy else 0.0
    rng, counts = np.random.default_rng([seed, int(sigma * 1000), int((excess + 5) * 1000)]), {r: Counter() for r in ("M1", "fixed limits", "two sigma")}
    for _ in range(REPEATS):
        status, value, s, a = case(allowed + excess, sigma, rng)
        counts["M1"][status] += 1
        counts["fixed limits"][fixed_limits(value, s, a)] += 1
        counts["two sigma"][two_sigma(value, s, a)] += 1
    return name, sigma, excess, {r: {k: c[k] / REPEATS for k in ("PASS", "FAIL", "UNVERIFIABLE")} for r, c in counts.items()}


def main():
    jobs = [(name, s, e, i) for i, name in enumerate(CASES) for s in SIGMAS for e in EXCESS]
    with Pool() as pool:
        done = pool.map(cell, jobs, chunksize=1)
    curves, wrong = {}, {}
    for name, s, e, rules in done:
        for rule, share in rules.items():
            curves.setdefault(name, {}).setdefault(rule, {}).setdefault(str(s), {})[str(e)] = share
            # exactly at the limit the rule is kept, so a failure is wrong; beyond it a pass is wrong
            bad = share["FAIL"] if e <= 0 else share["PASS"]
            wrong.setdefault(rule, {}).setdefault(str(s), {"false alarm": [], "missed": []})["false alarm" if e <= 0 else "missed"].append(bad)
    print(f"{'':16}{'survey error':>14}  worst false alarm   violations passed")
    summary = {}
    for rule, by_sigma in wrong.items():
        for s, v in by_sigma.items():
            summary.setdefault(rule, {})[s] = {"worst_false_alarm": round(max(v["false alarm"]), 4), "worst_share_of_violations_passed": round(max(v["missed"]), 4),
                                               "mean_share_of_violations_passed": round(float(np.mean(v["missed"])), 4)}
            print(f"{rule:16}{s + ' m':>14}  {max(v['false alarm']):16.1%}   worst {max(v['missed']):.1%}, average {np.mean(v['missed']):.1%}")
    # Whole storeys and broken shapes, where size is not the question
    rng, extra = np.random.default_rng(0), {}
    for s in (0.05, 0.2, 0.5, 1.0):
        extra[str(s)] = {name: {k: round(v / REPEATS, 4) for k, v in Counter(extra_storey(d, s, rng) for _ in range(REPEATS)).items()}
                         for name, d in (("one storey too many", 3.0), ("as planned", 0.0))}
    print("whole buildings of 12 storeys:", extra)
    sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "backend" / "tests" / "integration"))
    from test_validation_pipeline import check  # the full set of rules on a building model
    tower, planted = generate_mz1_hero_tower(), {}
    for kind, make in GENERATORS.items():
        hits = 0
        for k in range(12):
            damaged, manifest = make(tower, rng=np.random.default_rng(k))
            hits += manifest.expected_rule_failure in {f.predicate for f in check(damaged, tower) if f.status == "FAIL"}
        planted[kind.value] = {"found": hits, "of": 12, "ci95": [round(v, 3) for v in wilson(hits, 12)]}
    clean = [f for f in check(tower, tower) if f.status != "PASS"]
    print("planted defects in an exact model:", {k: f"{v['found']}/{v['of']}" for k, v in planted.items()}, "| findings on the clean model:", len(clean))
    save("E03_defects", {"question": "Which violations are found at which survey accuracy, and how often is a rule wrong?", "data": "simulated surveys",
                         "repeats": REPEATS, "summary": summary, "curves": curves, "one_extra_storey": extra, "planted_in_exact_model": planted,
                         "findings_on_clean_model": len(clean)})


if __name__ == "__main__":
    main()
