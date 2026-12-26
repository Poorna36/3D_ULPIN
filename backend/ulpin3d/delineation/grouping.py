"""Group rooms into flats from pair scores.

Pair scores contradict each other: A belongs to B, B to C, but A not to C. The grouping with the best total score that
is free of contradictions is found by integer programming (correlation clustering, also called multicut). Common areas
are chosen in the same step, because a room is either common or part of exactly one flat.
"""
from __future__ import annotations

from collections import deque
from typing import Dict, List, Optional

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

COMMON = -1


def _logit(p: np.ndarray) -> np.ndarray:
    p = np.clip(np.asarray(p, float), 1e-4, 1 - 1e-4)
    return np.log(p / (1 - p))


def components(n: int, pairs: np.ndarray) -> np.ndarray:
    return connected_components(coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(n, n)), directed=False)[1]


def _path(start: int, goal: int, links: Dict[int, List[tuple]]) -> List[int]:
    """Edges of the shortest way from start to goal."""
    back, queue = {start: None}, deque([start])
    while queue:
        here = queue.popleft()
        if here == goal:
            break
        for there, edge in links.get(here, ()):
            if there not in back:
                back[there] = (here, edge)
                queue.append(there)
    out = []
    while back[goal] is not None:
        goal, edge = back[goal]
        out.append(edge)
    return out


def group_rooms(n: int, pairs: np.ndarray, p_same: np.ndarray, p_common: Optional[np.ndarray] = None,
                rounds: int = 60, time_limit: float = 10.0) -> np.ndarray:
    """Flat number of each room, or COMMON.

    `p_same` is the probability that a pair of neighbouring rooms belongs to one flat, `p_common` that a room is a
    common area (0 or 1 when the plan says so).
    """
    m = len(pairs)
    if n == 0:
        return np.zeros(0, int)
    common_score = _logit(np.zeros(n) if p_common is None else p_common)
    pair_score = _logit(p_same) if m else np.zeros(0)
    # Unknowns: one per pair (same flat?), one per room (common?).
    i, j, e = (pairs[:, 0], pairs[:, 1], np.arange(m)) if m else (np.zeros(0, int),) * 3
    row = np.arange(2 * m)
    a = coo_matrix((np.ones(4 * m), (np.tile(row, 2), np.concatenate([e, e, m + i, m + j]))), shape=(2 * m, m + n)).tocsr()
    rules = [LinearConstraint(a, -np.inf, 1.0)] if m else []          # a common room is in no flat
    x = np.zeros(m + n)
    for _ in range(rounds):
        solution = milp(-np.concatenate([pair_score, common_score]), constraints=rules, integrality=np.ones(m + n),
                        bounds=Bounds(0, 1), options={"time_limit": time_limit})
        if solution.x is None:
            raise RuntimeError(f"the optimiser found no grouping: {solution.message}")
        x = np.round(solution.x)
        joined = np.flatnonzero(x[:m] == 1)
        label = components(n, pairs[joined]) if m else np.arange(n)
        links: Dict[int, List[tuple]] = {}
        for k in joined:
            links.setdefault(int(pairs[k, 0]), []).append((int(pairs[k, 1]), int(k)))
            links.setdefault(int(pairs[k, 1]), []).append((int(pairs[k, 0]), int(k)))
        # A pair that was separated although both rooms are connected some other way is a contradiction.
        broken = [k for k in np.flatnonzero(x[:m] == 0) if label[pairs[k, 0]] == label[pairs[k, 1]]]
        if not broken:
            break
        rows, columns, values, upper = [], [], [], []
        for r, k in enumerate(broken):
            way = _path(int(pairs[k, 0]), int(pairs[k, 1]), links)
            rows += [r] * (len(way) + 1)
            columns += [*way, int(k)]
            values += [1.0] * len(way) + [-1.0]
            upper.append(len(way) - 1)
        rules.append(LinearConstraint(coo_matrix((values, (rows, columns)), shape=(len(broken), m + n)).tocsr(), -np.inf, upper))
    label = components(n, pairs[np.flatnonzero(x[:m] == 1)]) if m else np.arange(n)
    label = np.where(x[m:] == 1, COMMON, label)
    order = {old: new for new, old in enumerate(dict.fromkeys(label[label != COMMON].tolist()))}
    return np.array([COMMON if v == COMMON else order[v] for v in label.tolist()])
