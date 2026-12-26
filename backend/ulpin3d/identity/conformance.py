"""Conformance: properties every implementation of the ID scheme must have, checked completely where possible."""
from __future__ import annotations

import itertools
from dataclasses import dataclass
from typing import Any, Dict, Tuple

import numpy as np
import trimesh

from ulpin3d.identity.grammar import CROCKFORD_BASE32, ISO7064_CHARSET, compute_check_symbol, format_rid, parse_rid
from ulpin3d.identity.natural_key import compute_nk
from ulpin3d.identity.spatial_address import morton_decode_3d, morton_encode_3d


def _step(state: int, value: int) -> int:
    """One step of the check calculation of ISO 7064 MOD 37,36."""
    return (((state + value) % 36) or 36) * 2 % 37


def check_symbol_errors() -> Dict[str, Tuple[int, int]]:
    """(unnoticed, possible) for every single wrong character and every swap of two neighbours.

    The calculation is a machine with 36 states, so all cases can be counted instead of sampled. An error goes
    unnoticed when it leads to the same state as the correct text; every state leads to a different check character.
    """
    pairs = list(itertools.permutations(range(36), 2))
    wrong = sum(_step(s, a) == _step(s, b) for s in range(1, 37) for a, b in pairs)
    swapped = sum(_step(_step(s, a), b) == _step(_step(s, b), a) for s in range(1, 37) for a, b in pairs)
    return {"wrong_character": (wrong, 36 * len(pairs)), "swapped_neighbours": (swapped, 36 * len(pairs))}


@dataclass
class ConformanceReport:
    overall_passed: bool
    check_symbol: Dict[str, Tuple[int, int]]
    details: Dict[str, Any]


def run_conformance_suite(trials: int = 200, seed: int = 0) -> ConformanceReport:
    rng = np.random.default_rng(seed)
    letters = list(CROCKFORD_BASE32)

    def rid() -> str:
        return format_rid("".join(rng.choice(list(ISO7064_CHARSET), 14)), "B" + "".join(rng.choice(letters, 4)),
                          str(rng.choice(list("SBLUCPATEI"))), "".join(rng.choice(letters, 5)))

    ids = [rid() for _ in range(trials)]
    errors = check_symbol_errors()
    box = trimesh.creation.box(extents=[10.0, 15.0, 3.5])
    order, faces = rng.permutation(8), rng.permutation(12)
    shuffled = trimesh.Trimesh(box.vertices[order], np.argsort(order)[box.faces][faces], process=False)
    cells = rng.integers(0, 2 ** 21, (trials, 3))
    details = {
        "ids_round_trip": all(parse_rid(i).formatted == i for i in ids),
        "check_symbol_recomputes": all(compute_check_symbol(parse_rid(i).payload) == i[-1] for i in ids),
        "every_wrong_character_found": errors["wrong_character"][0] == 0,
        "natural_key_ignores_order": compute_nk(box).digest == compute_nk(shuffled).digest,
        "cell_codes_round_trip": all(morton_decode_3d(morton_encode_3d(*map(float, c))) == tuple(map(float, c)) for c in cells),
    }
    return ConformanceReport(all(details.values()), errors, details)
