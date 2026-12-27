"""Statute register: the law behind each object class, read from `backend/data/reference/statutes.yaml`."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from functools import lru_cache
from typing import Any, Dict

import yaml

from ulpin3d.identity.grammar import VALID_CLASSES
from ulpin3d.paths import REFERENCE


@dataclass(frozen=True)
class StatutoryAnchor:
    act_name: str
    section: str
    statutory_basis: str      # ENACTED, RESTRICTION, ASSUMED, UNVERIFIED or SANDBOX
    citation: str
    notes: str = ""
    source: str = ""
    checked_on: str = ""

    def to_dict(self) -> Dict[str, str]:
        return asdict(self)


@lru_cache(maxsize=1)
def register() -> Dict[str, Any]:
    return yaml.safe_load((REFERENCE / "statutes.yaml").read_text(encoding="utf-8"))


SANDBOX = StatutoryAnchor("None: invented model", "", "SANDBOX", "No law applies to an invented model")
NOT_COVERED = StatutoryAnchor("None found", "", "ASSUMED", "No provision found for this kind of object")


def get_statutory_anchor(cls: str, jurisdiction: str) -> StatutoryAnchor:
    """Law behind a class in a jurisdiction. An unknown jurisdiction never falls back to another one's law."""
    if cls not in VALID_CLASSES:
        raise ValueError(f"unknown object class {cls!r}")
    if jurisdiction == "SANDBOX":
        return SANDBOX
    data = register()
    entry = data["jurisdictions"].get(jurisdiction, {}).get(cls)
    if entry is None:
        return NOT_COVERED
    act = data["acts"][entry["act"]]
    return StatutoryAnchor(act["title"], entry["provision"], entry["status"], f"{act['title']}, {entry['provision']}",
                           entry["note"], act.get("source", ""), str(data["checked_on"]))
