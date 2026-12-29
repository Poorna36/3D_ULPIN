"""The rooms of this site that nobody invented, in one place.

Two sources feed it: backend/data/reference/known_rooms.yaml, where a person writes down a plan they have seen, and the platforms of
the metro stations, which OpenStreetMap drew. Everything else the views show inside a building is made up by a layout engine, and they
say so on the screen. A building missing here has no plan, which is not the same as having no rooms.

/api/buildings/{id}/plan serves this, and backend/scripts/campus_records.py writes the same thing into the site, so that a plan entered
once is drawn and served from the same numbers.
"""
from typing import Any, Dict, List

import yaml

from ulpin3d.api.demo import metro
from ulpin3d.paths import REFERENCE

LIST = REFERENCE / "known_rooms.yaml"
KINDS = ("plan", "measured")
NEEDED = ("x", "z", "w", "d", "label", "type")


def _checked(ident: str, plan: Dict[str, Any]) -> Dict[str, Any]:
    """A plan as it was written down, refused when it is missing what a room needs. A guessed size would end up as an area."""
    if plan.get("kind") not in KINDS:
        raise ValueError(f"{ident}: a plan is {' or '.join(KINDS)}, not {plan.get('kind')!r}")
    if not plan.get("source"):
        raise ValueError(f"{ident}: say where the plan comes from")
    levels = {}
    for level, rooms in (plan.get("levels") or {}).items():
        for n, room in enumerate(rooms, 1):
            missing = [k for k in NEEDED if room.get(k) is None]
            if missing:
                raise ValueError(f"{ident}, level {level}, room {n}: no {', '.join(missing)}")
            if room["w"] <= 0 or room["d"] <= 0:
                raise ValueError(f"{ident}, level {level}, room {n}: a room with no size")
        levels[int(level)] = [{**room} for room in rooms]
    if not levels:
        raise ValueError(f"{ident}: a plan with no level says nothing")
    return {**plan, "levels": levels}


def entered() -> Dict[str, Dict[str, Any]]:
    """What people wrote down by hand."""
    written = yaml.safe_load(LIST.read_text(encoding="utf-8")).get("plans") or {}
    return {ident: _checked(ident, plan) for ident, plan in written.items()}


def known() -> Dict[str, Dict[str, Any]]:
    """Every building whose rooms come from somewhere. A plan written by hand wins over the one read from the map."""
    found: Dict[str, Dict[str, Any]] = {}
    for city in metro.names():
        found.update(metro.plans(city))
    found.update(entered())
    return found


def of(building_id: str) -> Dict[str, Any]:
    """The plan of one building. Raises LookupError when its rooms would be invented."""
    plan = known().get(building_id)
    if plan is None:
        raise LookupError(f"No plan for '{building_id}'; its rooms would be invented")
    return plan


def buildings() -> List[str]:
    return sorted(known())
