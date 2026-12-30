"""The list of all models: what each one does, how good it was, and whether it is installed. The content is in ml/models/models.yaml."""
from __future__ import annotations

import hashlib
import json
from functools import lru_cache
from typing import Any, Dict, List

import yaml

from ulpin3d.compute.models import PHOTO_MODELS
from ulpin3d.paths import MODELS, ROOT

LIST = MODELS / "models.yaml"
RESULTS = ROOT / "ml" / "results"


@lru_cache(maxsize=32)
def _result(name: str) -> Dict[str, Any]:
    return json.loads((RESULTS / f"{name}.json").read_text(encoding="utf-8"))


def _said(entry: Any) -> str:
    """A sentence as it is, or with its number filled in from the result file."""
    if isinstance(entry, str):
        return entry
    name, *keys = entry["from"]
    value = _result(name)
    for k in keys:
        value = value[k]
    return entry["text"].format(f"{100 * value:.1f}%")


def entries() -> List[Dict[str, Any]]:
    return yaml.safe_load(LIST.read_text(encoding="utf-8"))["models"]


def damaged(entry: Dict[str, Any]) -> List[str]:
    """Files of a model that are missing or do not have the content they should have. A download is checked when it is fetched."""
    if "download" in entry:
        return [] if PHOTO_MODELS[entry["download"]].path.exists() else [entry["download"]]
    return [name for name, digest in entry["files"].items()
            if not (MODELS / name).exists() or hashlib.sha256((MODELS / name).read_bytes()).hexdigest() != digest]


def listed() -> List[Dict[str, Any]]:
    """The models as the server, the website and the command line show them."""
    out = []
    for m in entries():
        bad = damaged(m)
        out.append({k: m[k] for k in ("id", "name", "task", "kind", "used_in", "licence", "trained_on")} | {
            "measured": _said(m["measured"]), "india": _said(m["india"]), "installed": not bad,
            "to_install": (f"ulpin3d-models fetch {m['download']}" if "download" in m else "git restore ml/models") if bad else None})
    return out
