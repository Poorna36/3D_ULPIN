"""E1: which typing errors does the check character of the ID catch? Counted completely, not sampled.

    python ml/experiments/E01_check_character/run.py
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import save  # noqa: E402

from ulpin3d.identity.conformance import _step, check_symbol_errors  # noqa: E402

STEP = np.array([[_step(s, c) if s else 0 for c in range(36)] for s in range(37)])      # state after reading a character
states, c = np.arange(1, 37), np.arange(36)
pairs = [(a, b) for a in c for b in c if a != b]


def read(state, *text):
    for x in text:
        state = STEP[state, x]
    return state


errors = check_symbol_errors()
twins = sum(int((read(states, a, a) == read(states, b, b)).sum()) for a, b in pairs)
jumps = sum(int((read(states, a, m, b) == read(states, b, m, a)).sum()) for a, b in pairs for m in c)
errors["wrong_pair_of_equal_characters"] = (twins, 36 * len(pairs))
errors["swapped_around_one_character"] = (jumps, 36 * len(pairs) * 36)
rows = {k: {"unnoticed": u, "possible": n, "caught": round(1 - u / n, 6)} for k, (u, n) in errors.items()}
for k, v in rows.items():
    print(f"{k:32} {v['unnoticed']:6} of {v['possible']:8,} unnoticed, {v['caught']:.2%} caught")
save("E01_check_character", {"question": "Which typing errors does the check character catch?", "standard": "ISO 7064 MOD 37,36",
                             "method": "every state of the calculation and every error, counted", "results": rows})
