"""E4: what can a survey prove at best, are the stated probabilities right, and what if a survey is worse than it says?

    python ml/experiments/E04_provable/run.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save, wilson  # noqa: E402

from ulpin3d.validation.decision import decide, decide_within, smallest_provable  # noqa: E402

N = 20_000
rng = np.random.default_rng(0)
# Standard errors to try. Only the last one is a published figure for a data product; the others are assumptions.
ERRORS = {"0.02": "indoor laser scan (assumed)", "0.05": "drone photos with ground control (assumed)", "0.1": "airborne LiDAR (assumed)",
          "1.5": "good satellite height (assumed)", "5.9": "GlobalBuildingAtlas, Asia: published root mean square error"}
provable = {}
for text, what in ERRORS.items():
    s = float(text)
    least = smallest_provable(s)
    seen = least + rng.normal(0, s, N)
    found = sum(decide(float(v), 0.0, s).status == "FAIL" for v in seen)
    alarm = sum(decide(float(v), 0.0, s).status == "FAIL" for v in rng.normal(0, s, N))
    provable[text] = {"survey": what, "smallest_provable_m": round(least, 2), "found_in_simulation": round(found / N, 4),
                      "false_alarms_at_the_limit": round(alarm / N, 4), "storeys_of_3_m": round(least / 3, 2)}
    print(f"{text:>5} m  {what:58} proves {least:6.2f} m   found {found / N:.1%}   false alarms {alarm / N:.1%}")

calibration = {}
for name, rule in (("one-sided", lambda v, s: decide(v, 0.3, s)), ("two-sided", lambda v, s: decide_within(v, 0.3, s))):
    s = 0.15
    true = rng.uniform(-6 * s, 6 * s, 4 * N)                     # every true value equally likely, as the rule assumes
    claimed = np.array([rule(float(v), s).p_met for v in true + rng.normal(0, s, len(true))])
    kept = true <= 0.3 if name == "one-sided" else np.abs(true) <= 0.3
    bins = np.clip((claimed * 10).astype(int), 0, 9)
    calibration[name] = [{"claimed": round(float(claimed[bins == k].mean()), 3), "true_share": round(float(kept[bins == k].mean()), 3),
                          "ci95": [round(v, 3) for v in wilson(int(kept[bins == k].sum()), int((bins == k).sum()))], "cases": int((bins == k).sum())}
                         for k in range(10) if (bins == k).any()]
    print(name, "claimed against true:", [(c["claimed"], c["true_share"]) for c in calibration[name]])

# The rule trusts the error that comes with the survey. What if the survey is worse than it says?
understated = {}
for factor in (1.0, 1.25, 1.5, 2.0, 3.0):
    s = 0.05
    at_limit, beyond = rng.normal(0, factor * s, N), smallest_provable(s) + rng.normal(0, factor * s, N)
    understated[f"{factor:g}"] = {"false_alarms_at_the_limit": round(sum(decide(float(v), 0.0, s).status == "FAIL" for v in at_limit) / N, 4),
                                  "violations_passed": round(sum(decide(float(v), 0.0, s).status == "PASS" for v in beyond) / N, 4)}
    print(f"real error {factor:g} times the stated one:", understated[f"{factor:g}"])
save("E04_provable", {"question": "What can a survey prove at best, and are the stated probabilities right?", "data": "simulation, 20,000 surveys per row",
                      "false_alarms_allowed": 0.05, "detection_wanted": 0.90, "smallest_provable": provable, "calibration": calibration,
                      "error_understated_by_factor": understated})
