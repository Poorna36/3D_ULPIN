"""Shared by all experiments: where data and results are, splits, confidence intervals and result files."""
from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Sequence

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
EXTERNAL = Path(os.environ.get("ULPIN_EXTERNAL", ROOT / "ml" / "data"))
RESULTS = ROOT / "ml" / "results"


def split(key: Any, seed: str = "ulpin3d") -> str:
    """train (70%), validation (10%) or test (20%), fixed for ever by the key. Use a key that keeps relatives together."""
    u = int(hashlib.sha256(f"{seed}:{key}".encode()).hexdigest()[:8], 16) / 2 ** 32
    return "train" if u < 0.7 else "validation" if u < 0.8 else "test"


def wilson(hits: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    """95% interval of a share."""
    if n == 0:
        return float("nan"), float("nan")
    p, d = hits / n, 1 + z * z / n
    middle, half = (p + z * z / (2 * n)) / d, z * ((p * (1 - p) + z * z / (4 * n)) / n) ** 0.5 / d
    return middle - half, middle + half


def bootstrap(groups: Sequence[Any], statistic: Callable[[np.ndarray], float], repeats: int = 1000, seed: int = 0) -> tuple[float, float]:
    """95% interval of a statistic of row numbers. Whole groups (buildings, sites) are drawn, because rows inside one
    are not independent."""
    rng = np.random.default_rng(seed)
    groups = np.asarray(groups)
    names, inverse = np.unique(groups, return_inverse=True)
    rows = [np.flatnonzero(inverse == k) for k in range(len(names))]
    values = [statistic(np.concatenate([rows[k] for k in rng.integers(0, len(names), len(names))])) for _ in range(repeats)]
    return float(np.percentile(values, 2.5)), float(np.percentile(values, 97.5))


def environment() -> Dict[str, Any]:
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    changed = subprocess.run(["git", "status", "--porcelain", "backend/ulpin3d", "ml/experiments"], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return {"date": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "commit": commit + ("+changes" if changed else ""),
            "python": platform.python_version(), "machine": platform.machine(), "system": platform.system()}


def plain(v: Any) -> Any:
    """Numbers and lists as JSON knows them."""
    if isinstance(v, dict):
        return {str(k): plain(x) for k, x in v.items()}
    if isinstance(v, (list, tuple, np.ndarray)):
        return [plain(x) for x in v]
    return v.item() if hasattr(v, "item") else v


def not_computed(v: Any, where: str = "") -> list[str]:
    """Places of all values that are not a number. A missing value on purpose is None and is not listed."""
    if isinstance(v, dict):
        return [p for k, x in v.items() for p in not_computed(x, f"{where} / {k}")]
    if isinstance(v, (list, tuple, np.ndarray)):
        return [p for k, x in enumerate(v) for p in not_computed(x, f"{where} / {k}")]
    v = v.item() if hasattr(v, "item") else v
    return [where.removeprefix(" / ")] if isinstance(v, float) and not np.isfinite(v) else []


def save(name: str, result: Dict[str, Any], mode: Optional[str] = None) -> Path:
    """Write `ml/results/<name>.json`, or `ml/results/<mode>/<name>.json` for experiments that depend on the compute mode."""
    if lost := not_computed(result):
        raise ValueError(f"{name}: {len(lost)} values could not be computed, for example {lost[0]}")
    path = (RESULTS / mode if mode else RESULTS) / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(plain({"experiment": name, **result, "environment": environment()}), indent=1, allow_nan=False) + "\n",
                    encoding="utf-8")
    print(f"wrote {path.relative_to(ROOT)}")
    return path
