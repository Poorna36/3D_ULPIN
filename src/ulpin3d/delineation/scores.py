"""M3: how likely do two rooms belong to one flat, and is a room a common area? Learned from real homes."""
from __future__ import annotations

import json
from functools import lru_cache
from typing import Any, Dict, List, Optional, Tuple

import numpy as np

from ulpin3d.compute.models import MODELS, run
from ulpin3d.delineation.rooms import DOORS, PAIR_FEATURES, USE, USES, RoomGraph

ALWAYS_COMMON = {"STAIR", "LIFT"}
FOLDER = MODELS / "units"


def tree_scores(graph: RoomGraph) -> Tuple[np.ndarray, np.ndarray]:
    """Probabilities (pair is one flat, room is common) from the boosted trees of the Normal mode."""
    same = run(FOLDER / "trees_same_flat.onnx", {"x": graph.edge}, ["probabilities"])[0][:, 1] if len(graph.pairs) else np.zeros(0)
    common = run(FOLDER / "trees_common_area.onnx", {"x": graph.context}, ["probabilities"])[0][:, 1] if graph.n else np.zeros(0)
    return same, common


def network_inputs(graph: RoomGraph) -> Tuple[np.ndarray, np.ndarray]:
    """Room and pair features for the graph network: uses as separate columns, sizes on a log scale, and a mark for
    plans that show no doors."""
    node, pair = graph.node, graph.pair
    doors, pair_doors = node[:, DOORS], pair[:, PAIR_FEATURES.index("doors")]
    rest = np.column_stack([np.log1p(node[:, 1]), np.log(node[:, 2]), node[:, 3], node[:, 4] / 5, np.nan_to_num(doors) / 3,
                            np.isnan(doors), node[:, 6] * 10])
    nodes = np.hstack([np.eye(len(USES))[node[:, USE].astype(int)], rest]).astype(np.float32)
    pairs = np.column_stack([pair[:, 0] * 5, np.exp(-pair[:, 0] / 0.05), np.log1p(pair[:, 1]), np.nan_to_num(pair_doors), np.isnan(pair_doors),
                             pair[:, 3] / 3]).astype(np.float32)
    return nodes, pairs


def network_scores(graph: RoomGraph, device: str = "cpu") -> Tuple[np.ndarray, np.ndarray]:
    """The same two probabilities from the graph network of the High-end mode."""
    if len(graph.pairs) == 0:
        return np.zeros(0), np.zeros(graph.n)
    node, pair = network_inputs(graph)
    same, common = run(FOLDER / "network.onnx", {"node": node, "pair": pair, "index": graph.pairs.T.astype(np.int64),
                                                 "graph": np.zeros(graph.n, np.int64), "graph_ids": np.zeros(1, np.int64)}, device=device)
    return 1 / (1 + np.exp(-same.astype(float))), 1 / (1 + np.exp(-common.astype(float)))


def scores(graph: RoomGraph, mode: str = "normal", device: str = "cpu") -> Tuple[np.ndarray, np.ndarray, str]:
    """Pair and common-area probabilities of the chosen mode, and the name of the model that gave them."""
    if mode == "high":
        return (*network_scores(graph, device), "network")
    if mode == "normal":
        return (*tree_scores(graph), "trees")
    raise ValueError(f"unknown mode {mode!r}")


def flat_features(graph: RoomGraph, label: np.ndarray, same: np.ndarray) -> np.ndarray:
    """What makes a proposed flat believable, one row per flat: its weakest link inside, its strongest link to the
    outside, its size, and whether it has a kitchen or a bathroom."""
    a, b = graph.pairs[:, 0], graph.pairs[:, 1]
    logit = np.log(np.clip(same, 1e-4, 1 - 1e-4) / (1 - np.clip(same, 1e-4, 1 - 1e-4)))
    rows = []
    for k in range(int(label.max(initial=-1)) + 1):
        mine = label == k
        inside, across = mine[a] & mine[b], mine[a] ^ mine[b]
        uses = {graph.uses[i] for i in np.flatnonzero(mine)}
        # The weakest link that is really needed: every room has to be held by at least one good pair.
        best = np.full(graph.n, -9.2)
        np.maximum.at(best, a[inside], logit[inside])
        np.maximum.at(best, b[inside], logit[inside])
        rows.append([best[mine].min() if mine.sum() > 1 else 0.0, logit[across].max() if across.any() else -9.2, np.log(mine.sum()),
                     float(mine.sum() == 1), float(not uses & {"KITCHEN", "BATH"}), float(uses == {"UNKNOWN"})])
    return np.array(rows).reshape(-1, 6)


@lru_cache(maxsize=1)
def _confidence_models() -> Dict[str, Any]:
    return json.loads((FOLDER / "confidence.json").read_text(encoding="utf-8"))


def confidence(graph: RoomGraph, label: np.ndarray, same: np.ndarray, model: str) -> List[Optional[float]]:
    """How often proposals like these were exactly right on homes the model had not seen."""
    c = _confidence_models().get(model)
    no_walls = len(graph.pairs) > 0 and graph.pair[:, 0].max() < 0.01
    if c is None or no_walls:           # never measured, or a plan without walls: the homes used for this all show walls
        return [None] * (int(label.max(initial=-1)) + 1)
    x = (flat_features(graph, label, same) - np.array(c["mean"])) / np.array(c["scale"])
    return [round(float(p), 3) for p in 1 / (1 + np.exp(-(x @ np.array(c["weights"]) + c["intercept"])))]
