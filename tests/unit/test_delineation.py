"""M3: the optimiser finds the best grouping, and the order of the rooms does not matter."""
import itertools

import numpy as np
import pytest
from shapely.geometry import Polygon, box

from ulpin3d.delineation.grouping import COMMON, group_rooms
from ulpin3d.delineation.rooms import build_graph, room_use
from ulpin3d.delineation.scores import network_scores
from ulpin3d.delineation.units import H3Delineator, flat_outline


def value(label, pairs, same, common):
    """Total score of a grouping, or minus infinity when a flat is not connected."""
    logit = lambda p: np.log(p / (1 - p))  # noqa: E731
    total = sum(logit(common[i]) for i in np.flatnonzero(label == COMMON))
    joined = [k for k, (a, b) in enumerate(pairs) if label[a] == label[b] != COMMON]
    parent = list(range(len(label)))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for k in joined:
        parent[root(pairs[k][0])] = root(pairs[k][1])
    for flat in set(label.tolist()) - {COMMON}:
        if len({root(i) for i in np.flatnonzero(label == flat)}) > 1:
            return -np.inf
    return total + sum(logit(same[k]) for k in joined)


def all_groupings(n):
    """Every way to put n rooms into flats or leave them common."""
    def extend(label):
        if len(label) == n:
            yield np.array(label)
            return
        for k in range(COMMON, max(label, default=COMMON) + 2):
            yield from extend([*label, k])
    yield from extend([])


@pytest.mark.parametrize("seed", range(12))
def test_no_other_grouping_has_a_better_score(seed):
    rng = np.random.default_rng(seed)
    n = int(rng.integers(3, 7))
    pairs = np.array([p for p in itertools.combinations(range(n), 2) if rng.random() < 0.7] or [(0, 1)])
    same, common = rng.uniform(0.02, 0.98, len(pairs)), rng.uniform(0.02, 0.6, n)
    found = value(group_rooms(n, pairs, same, common), pairs, same, common)
    assert found == pytest.approx(max(value(g, pairs, same, common) for g in all_groupings(n)), abs=1e-6)


def test_contradicting_scores_are_resolved():
    """A belongs to B, B to C, but A clearly not to C: the weakest claim gives way."""
    label = group_rooms(3, np.array([[0, 1], [1, 2], [0, 2]]), np.array([0.9, 0.7, 0.01]))
    assert label.tolist() == [0, 0, 1]


def storey():
    """Two mirrored flats of three rooms on both sides of a stair, with a thick wall between flat and stair."""
    left = [box(0, 0, 4, 5), box(4.12, 0, 8, 5), box(0, 5.12, 8, 9)]
    right = [Polygon([(18.6 - x, y) for x, y in r.exterior.coords]) for r in left]
    doors = [box(4, 2, 4.12, 2.9), box(1, 5, 1.9, 5.12), box(8, 6, 8.3, 7)]
    doors += [Polygon([(18.6 - x, y) for x, y in d.exterior.coords]) for d in doors]
    return [*left, *right, box(8.3, 0, 10.3, 9)], ["ROOM", "BATH", "LIVING", "ROOM", "BATH", "LIVING", "STAIR"], doors


def test_two_flats_around_a_stair_in_any_order():
    rooms, uses, doors = storey()
    rng = np.random.default_rng(0)
    for _ in range(5):
        order = rng.permutation(len(rooms))
        level = {"level_no": 1, "level_name": "1", "z_bottom": 3.0, "height": 3.0, "doors": [list(d.exterior.coords) for d in doors], "rooms": [
            {"room_id": str(i), "label": uses[i], "room_type": "UNIT", "polygon": list(rooms[i].exterior.coords), "area_sqm": rooms[i].area,
             "assigned_unit": None} for i in order]}
        units = H3Delineator.delineate_level(level)
        assert sorted(sorted(u.rooms) for u in units if u.cls == "U") == [["0", "1", "2"], ["3", "4", "5"]]
        assert [u.rooms for u in units if u.cls == "C"] == [["6"]]
        assert all(u.mesh.is_watertight and u.confidence > 0.5 for u in units if u.cls == "U")


def test_scores_do_not_depend_on_the_order_of_rooms():
    rooms, uses, doors = storey()
    order = [3, 6, 0, 5, 1, 4, 2]
    a, b = build_graph(rooms, uses, doors), build_graph([rooms[i] for i in order], [uses[i] for i in order], doors)
    first = {frozenset(p): s for p, s in zip(a.pairs.tolist(), network_scores(a)[0])}
    second = {frozenset(order[i] for i in p): s for p, s in zip(b.pairs.tolist(), network_scores(b)[0])}
    assert first.keys() == second.keys() and all(first[k] == pytest.approx(second[k], abs=1e-4) for k in first)


def test_a_flat_includes_its_inner_walls_but_nothing_of_its_neighbours():
    a, b, neighbour = box(0, 0, 4, 5), box(4.2, 0, 8, 5), box(0, 5.2, 8, 9)
    outline = flat_outline([a, b], [neighbour])
    assert outline.area == pytest.approx(40.0, abs=0.01) and outline.intersection(neighbour).area < 1e-9


def test_labels_from_plans():
    assert [room_use(x) for x in ("Master Bedroom", "W.C. / WC", "Staircase", "Balcony", "Kitchen", "Passage", "xyz")] == \
        ["ROOM", "BATH", "STAIR", "OUTDOOR", "KITCHEN", "CORRIDOR", "UNKNOWN"]
