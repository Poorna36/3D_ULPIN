"""Invented storeys of residential towers: a landing with stairs and often a lift, and two or four flats around it.

They are not a sample of anything and stand for no real building. They answer one question: does the model still work on a plan that is drawn
in another way than its Swiss training data? They were never used for training.
"""
import numpy as np
from shapely.geometry import box


def _row(rng, x0, x1, count, wall):
    """Edges of `count` rooms side by side between x0 and x1."""
    share = rng.uniform(0.8, 1.4, count)
    width = (x1 - x0 - (count - 1) * wall) * share / share.sum()
    left = x0 + np.concatenate([[0], np.cumsum(width + wall)[:-1]])
    return list(zip(left, left + width))


def _door(rng, a, b, low, high, along_x):
    """A door opening of 80 to 100 cm in the wall between `low` and `high`, somewhere along the common stretch from a to b."""
    size = min(rng.uniform(0.8, 1.0), b - a)
    s = rng.uniform(a, b - size)
    return box(s, low, s + size, high) if along_x else box(low, s, high, s + size)


def _flat(rng, wall, outer):
    """Rooms, labels and doors of one flat. Its entrance is on the right side."""
    w, bedrooms = rng.uniform(8, 13), int(rng.integers(1, 4))
    rooms, doors = [], []
    low, hall = rng.uniform(3.2, 4.6), rng.uniform(1.0, 1.4)
    y1, y2 = low + wall, low + wall + hall
    top = y2 + wall + rng.uniform(3.0, 4.2)
    columns = _row(rng, 0, w, bedrooms, wall)
    passage = rng.random() < 0.6                     # rooms open to a passage, or straight to the living room
    if passage:
        lower = _row(rng, 0, w, 3, wall)
        rooms += [("Living", box(lower[0][0], 0, lower[0][1], low)), ("Kitchen", box(lower[1][0], 0, lower[1][1], low)),
                  ("Toilet", box(lower[2][0], 0, lower[2][1], low)), ("Passage", box(0, y1, w, y2))]
        doors += [_door(rng, a, b, low, y1, True) for a, b in lower]
        entrance = (y1, y2)
    else:
        lower = _row(rng, 0, w * rng.uniform(0.35, 0.5), 1, wall)[0]
        rooms += [("Living", box(lower[1] + wall, 0, w, y2)), ("Kitchen", box(0, 0, lower[1], low * 0.6)), ("Toilet", box(0, low * 0.6 + wall, lower[1], y2))]
        doors += [_door(rng, 0.2, low * 0.6, lower[1], lower[1] + wall, False), _door(rng, low * 0.6 + wall, y2, lower[1], lower[1] + wall, False)]
        columns = [(a, b) for a, b in columns]
        entrance = (0.3, y2)
    for k, (a, b) in enumerate(columns):
        start, reach = y2 + wall, (a, b) if passage else (max(a, lower[1] + wall), b)
        if reach[1] - reach[0] < 1.0:                # this bedroom does not touch the living room: it becomes part of the next one
            columns[k + 1] = (a, columns[k + 1][1]) if k + 1 < len(columns) else columns[k]
            continue
        if b - a > 4.5 and rng.random() < 0.6:       # attached bathroom
            cut = b - rng.uniform(1.4, 1.9)
            rooms += [(f"Bedroom {k + 1}", box(a, start, cut - wall, top)), ("Attached toilet", box(cut, start, b, top))]
            doors.append(_door(rng, start + 0.2, top - 0.2, cut - wall, cut, False))
            reach = (reach[0], min(reach[1], cut - wall))
        else:
            rooms.append((f"Bedroom {k + 1}", box(a, start, b, top)))
        if reach[1] - reach[0] > 0.8:
            doors.append(_door(rng, *reach, y2, start, True))
    if rng.random() < 0.6:                           # balcony in front of the living room
        a, _, b, _ = rooms[0][1].bounds
        rooms.append(("Balcony", box(a, -outer - rng.uniform(1.1, 1.7), b, -outer)))
        doors.append(_door(rng, a, b, -outer, 0, True))
    return rooms, doors, w, top, entrance


def storey(rng):
    """(rooms, labels, doors, flat of each room or -1). Flats are mirrored at the core, as in most towers."""
    wall, outer = rng.uniform(0.10, 0.15), rng.uniform(0.20, 0.30)
    core, floors = rng.uniform(2.4, 4.0), int(rng.integers(1, 3))
    rooms, labels, doors, truth = [], [], [], []
    height = 0.0
    entries = []
    for level in range(floors):
        flat, openings, w, top, entrance = _flat(rng, wall, outer)
        middle = outer + core / 2                     # distance from the flat to the axis of the core
        for side in (0, 1):
            def place(b):
                x0, y0, x1, y1 = b.bounds
                x0, x1 = x0 - w - middle, x1 - w - middle
                if side:
                    x0, x1 = -x1, -x0
                if level:                              # the second pair of flats lies behind the first, turned round
                    y0, y1 = height + top - y1, height + top - y0
                return box(x0, y0, x1, y1)
            number = len(set(truth) - {-1})
            for name, shape in flat:
                rooms.append(place(shape))
                labels.append(name)
                truth.append(number)
            doors += [place(d) for d in openings]
            doors.append(place(_door(rng, *entrance, w, w + outer, False)))
        entries.append((height + (top - entrance[1] if level else entrance[0]), height + (top - entrance[0] if level else entrance[1])))
        height += top + outer
    low, high = entries[0][0], entries[-1][1]         # the landing reaches all entrances
    parts = [("Lobby", box(-core / 2, low, core / 2, high))]
    stair = box(-core / 2, low - wall - rng.uniform(2.6, 4.2), core / 2, low - wall)
    parts.append(("Staircase", stair))
    doors.append(_door(rng, -core / 2, core / 2, low - wall, low, True))
    if rng.random() < 0.7:
        parts.append(("Lift", box(-core / 2, high + wall, core / 2, high + wall + rng.uniform(1.6, 2.2))))
        doors.append(_door(rng, -core / 2, core / 2, high, high + wall, True))
    for name, shape in parts:
        rooms.append(shape)
        labels.append(name)
        truth.append(-1)
    return rooms, labels, doors, np.array(truth)
