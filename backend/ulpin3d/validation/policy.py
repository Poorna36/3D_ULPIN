"""Limits of the checks, read from `backend/data/reference/policy.yaml`."""
from __future__ import annotations

from functools import lru_cache
from typing import Any, Dict, List

import yaml

from ulpin3d.paths import REFERENCE


@lru_cache(maxsize=1)
def _policy() -> Dict[str, Any]:
    return yaml.safe_load((REFERENCE / "policy.yaml").read_text(encoding="utf-8"))


def limit(name: str) -> float:
    return float(_policy()["limits"][name]["value"])


def evidence_for(cls: str) -> List[str]:
    """Evidence classes that can check an object of this class against a survey."""
    return _policy()["evidence"][cls]
