"""Rooms of a storey as a graph: which rooms touch, how thick the wall between them is, and which doors join them."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional, Sequence

import numpy as np
import shapely
from shapely import STRtree
from shapely.geometry import Polygon

NEAR_M = 0.60           # rooms further apart than this are not neighbours
DOOR_REACH_M = 0.35     # a door opening lies in the wall, so it is a little away from both rooms

USES = ("UNKNOWN", "ROOM", "LIVING", "KITCHEN", "BATH", "CORRIDOR", "OUTDOOR", "STORE", "STAIR", "LIFT", "OTHER")
_WORDS = (("STAIR", ("STAIR", "STEPS")), ("LIFT", ("LIFT", "ELEVATOR")), ("OUTDOOR", ("BALCON", "LOGGIA", "TERRACE", "VERANDA", "PATIO", "GARDEN")),
          ("BATH", ("BATH", "TOILET", "WC", "SHOWER", "WASH ROOM")), ("KITCHEN", ("KITCHEN", "PANTRY")),
          ("LIVING", ("LIVING", "HALL", "DINING", "DRAWING")), ("ROOM", ("BED", "STUDY", "ROOM", "OFFICE")),
          ("CORRIDOR", ("CORRIDOR", "PASSAGE", "LOBBY", "FOYER", "ENTRANCE")), ("STORE", ("STORE", "UTILITY", "CLOSET", "WARDROBE")))

NODE_FEATURES = ("use", "area", "aspect", "compactness", "neighbours", "doors", "share_of_floor")
PAIR_FEATURES = ("wall_thickness", "shared_length", "doors", "shared_neighbours")
EDGE_FEATURES = (*PAIR_FEATURES, "use_a", "use_b", "area_a", "area_b", "neighbours_a", "neighbours_b", "doors_a", "doors_b",
                 "kitchens", "bathrooms", "stairs", "rooms")
USE, DOORS = NODE_FEATURES.index("use"), NODE_FEATURES.index("doors")


def room_use(*names: Optional[str]) -> str:
    """Use of a room from its label on the plan, or UNKNOWN."""
    text = " ".join(n for n in names if n).upper().replace("_", " ")
    return next((use for use, words in _WORDS if any(w in text for w in words)), "UNKNOWN")


@dataclass
class RoomGraph:
    uses: List[str]
    pairs: np.ndarray                      # (m, 2) neighbouring rooms
    node: np.ndarray                       # (n, len(NODE_FEATURES))
    pair: np.ndarray                       # (m, len(PAIR_FEATURES))
    truth: Optional[np.ndarray] = field(default=None)   # flat number of each room, -1 for common areas (training data only)

    @property
    def n(self) -> int:
        return len(self.node)

    @property
    def edge(self) -> np.ndarray:
        """One row per pair for the pair score. The two rooms are sorted by use and size, so their order does not matter."""
        a, b = self.pairs[:, 0], self.pairs[:, 1]
        rank = self.node[:, USE] * 1e6 + self.node[:, 1]
        first, second = np.where(rank[a] <= rank[b], a, b), np.where(rank[a] <= rank[b], b, a)
        columns = [self.pair]
        for name in ("use", "area", "neighbours", "doors"):
            k = NODE_FEATURES.index(name)
            columns.append(np.column_stack([self.node[first, k], self.node[second, k]]))
        labelled = np.any(self.node[:, USE] > 0)
        counts = [np.sum(self.node[:, USE] == USES.index(u)) if labelled else np.nan for u in ("KITCHEN", "BATH", "STAIR")]
        columns.append(np.tile([*counts, self.n], (len(self.pairs), 1)))
        return np.hstack(columns).astype(np.float32)

    @property
    def context(self) -> np.ndarray:
        """One row per room for the question "is this a common area?": the room itself and what lies around it."""
        a, b = self.pairs[:, 0], self.pairs[:, 1]
        here, there, both = np.concatenate([a, b]), np.concatenate([b, a]), np.vstack([self.pair, self.pair])
        around = np.zeros((self.n, len(USES)))
        np.add.at(around, (here, self.node[there, USE].astype(int)), 1.0)
        door = both[:, PAIR_FEATURES.index("doors")]
        by_door = np.zeros((self.n, len(USES)))
        np.add.at(by_door, (here, self.node[there, USE].astype(int)), np.nan_to_num(door))
        if np.isnan(door).any():
            by_door[:] = np.nan
        thin, wide = np.full(self.n, np.inf), np.zeros(self.n)
        np.minimum.at(thin, here, both[:, 0])
        np.maximum.at(wide, here, both[:, 0])
        thin[np.isinf(thin)] = np.nan
        return np.hstack([self.node, around, by_door, thin[:, None], wide[:, None], np.full((self.n, 1), float(self.n))]).astype(np.float32)

    def without(self, labels: bool = False, doors: bool = False) -> "RoomGraph":
        """The same storey as a poorer plan would show it: without room labels, without doors, or both."""
        node, pair, uses = self.node.copy(), self.pair.copy(), self.uses
        if labels:
            node[:, USE], uses = 0, ["UNKNOWN"] * self.n
        if doors:
            node[:, DOORS], pair[:, PAIR_FEATURES.index("doors")] = np.nan, np.nan
        return RoomGraph(uses, self.pairs, node, pair, self.truth)


def build_graph(rooms: Sequence[Polygon], uses: Sequence[str], doors: Optional[Sequence] = None) -> RoomGraph:
    """Graph of a storey. `doors=None` means the plan shows no doors, which is not the same as "there are none".

    A door between two rooms is there or not. How many outlines a file uses for it is never counted: the Swiss training data lists
    three in four entrance doors more than once, but only one in twenty inner doors, and a model that saw the count read the answer
    from it.
    """
    n = len(rooms)
    if n == 0:
        return RoomGraph([], np.zeros((0, 2), int), np.zeros((0, len(NODE_FEATURES))), np.zeros((0, len(PAIR_FEATURES))))
    shapes = np.asarray(rooms, dtype=object)
    area, length, bounds = shapely.area(shapes), shapely.length(shapes), shapely.bounds(shapes)
    size = np.maximum(bounds[:, 2:] - bounds[:, :2], 0.1)
    tree = STRtree(shapes)
    a, b = tree.query(shapes, predicate="dwithin", distance=NEAR_M)
    pairs = np.column_stack([a[a < b], b[a < b]])
    m = len(pairs)
    left, right = shapes[pairs[:, 0]], shapes[pairs[:, 1]]
    thickness = shapely.distance(left, right)
    # The wall they share: how much of each outline runs close to the other room, on average of both.
    reach = thickness + 0.10
    shared = (shapely.length(shapely.intersection(shapely.boundary(left), shapely.buffer(right, reach, quad_segs=2)))
              + shapely.length(shapely.intersection(shapely.boundary(right), shapely.buffer(left, reach, quad_segs=2)))) / 2
    links = np.zeros((n, n), bool)
    links[pairs[:, 0], pairs[:, 1]] = links[pairs[:, 1], pairs[:, 0]] = True

    door_pairs, door_count = np.zeros(m), np.zeros(n)
    if doors is None:
        door_pairs[:], door_count[:] = np.nan, np.nan
    elif len(doors):
        openings = np.asarray(doors, dtype=object)
        d, r = tree.query(openings, predicate="dwithin", distance=DOOR_REACH_M)
        distance = shapely.distance(openings[d], shapes[r])
        index = {(int(i), int(j)): k for k, (i, j) in enumerate(pairs)}
        for number in np.unique(d):
            mine = np.flatnonzero(d == number)
            joined = sorted(int(x) for x in r[mine[np.argsort(distance[mine], kind="stable")][:2]])      # a door joins two rooms
            if tuple(joined) in index:
                door_pairs[index[tuple(joined)]] = 1
        for side in (0, 1):
            np.add.at(door_count, pairs[:, side], door_pairs)              # neighbours that a room reaches through a door

    node = np.column_stack([[USES.index(u) for u in uses], area, size.max(axis=1) / size.min(axis=1),
                            4 * np.pi * area / np.maximum(length, 0.1) ** 2, links.sum(axis=1), door_count, area / max(area.sum(), 1e-9)])
    pair = np.column_stack([thickness, shared, door_pairs, (links[pairs[:, 0]] & links[pairs[:, 1]]).sum(axis=1)])
    return RoomGraph(list(uses), pairs, node, pair)
