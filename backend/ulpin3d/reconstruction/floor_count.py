"""M4: how many floors does a building have, judging from the outside?

The answer is a range, not a number. A tree model estimates how likely each count is for a height and a footprint area.
Conformal calibration then chooses how unlikely a count may be before it is left out, so that the range holds the true
count for 95% of buildings like those used for calibration (Vovk et al. 2005; Sadinle et al. 2019). When the range is
too wide to be useful, or no similar buildings were seen, the answer is "cannot tell".

The promise holds only for buildings like the calibration ones. `recalibrate` adapts it with a few dozen local
buildings; experiment E6 shows how much that matters in India.
"""
from __future__ import annotations

import json
import math
from dataclasses import dataclass, replace
from functools import lru_cache
from typing import Dict, Optional, Sequence, Tuple

import numpy as np

from ulpin3d.compute.models import MODELS, run
from ulpin3d.validation.decision import Decision, cannot_decide

FOLDER = MODELS / "floors"
MISS = 0.05                # share of buildings whose true count may lie outside the range: the same 5% as in decision.py
TOP = 10                   # counts above this form one class, "more than 10"
GROUPS = (5, TOP)          # separate calibration when the most likely count is up to 5, up to 10, or above
WIDEST = 2                 # a range with more counts than this is no answer


@dataclass(frozen=True)
class FloorRange:
    low: Optional[int]
    high: Optional[int]           # None with a `low`: no upper limit
    best: Optional[int]           # None: more than TOP
    reason: str = ""

    @property
    def abstains(self) -> bool:
        return self.low is None

    def __str__(self) -> str:
        if self.abstains:
            return "cannot tell"
        return f"{self.low} or more" if self.high is None else str(self.low) if self.low == self.high else f"{self.low} to {self.high}"

    def agrees_with(self, planned: int) -> Decision:
        """Does this range support the planned number of floors?"""
        if self.abstains:
            return cannot_decide(self.reason)
        if planned < self.low or (self.high is not None and planned > self.high):
            return Decision("FAIL", None, self.best, planned, None, None, None, f"{planned} floors are planned, but the height fits {self}.")
        if self.low == self.high:
            return Decision("PASS", None, self.best, planned, None, None, None, f"The height fits exactly {planned} floors.")
        return cannot_decide(f"The height fits {self} floors, so it cannot confirm {planned}.")


def table(height_m: Sequence[float], area_m2: Sequence[float]) -> np.ndarray:
    return np.log(np.column_stack([np.maximum(height_m, 0.5), np.maximum(area_m2, 1.0)])).astype(np.float32)


def as_class(floors: Sequence[float]) -> np.ndarray:
    return np.minimum(np.asarray(floors, int), TOP + 1) - 1


def conformal_quantile(scores: np.ndarray, miss: float) -> float:
    """Limit that covers the wanted share of new cases. Infinite when there are too few cases to know."""
    k = math.ceil((len(scores) + 1) * (1 - miss))
    return float(np.sort(scores)[k - 1]) if 0 < k <= len(scores) else math.inf


@dataclass(frozen=True)
class FloorCounter:
    limits: Tuple[float, ...]                      # per group: a count stays in the range while 1 - probability <= limit
    seen: Tuple[int, ...]                          # calibration buildings per group
    heights: Tuple[float, float]                   # heights covered by the calibration
    source: str
    miss: float = MISS
    stretch: float = 1.0                           # local heights are multiplied by this before the model sees them

    @classmethod
    @lru_cache(maxsize=1)
    def default(cls) -> "FloorCounter":
        d = json.loads((FOLDER / "calibration.json").read_text(encoding="utf-8"))
        return cls(tuple(math.inf if w is None else w for w in d["limits"]), tuple(d["seen"]), tuple(d["heights"]), d["source"], d["miss"],
                   d.get("stretch", 1.0))

    def probabilities(self, height_m: Sequence[float], area_m2: Sequence[float]) -> np.ndarray:
        """One row per building, one column per count 1, 2, … TOP, more."""
        x = table(np.asarray(height_m, float) * self.stretch, area_m2)
        return run(FOLDER / "floors.onnx", {"x": x}, ["probabilities"])[0]

    @staticmethod
    def group(p: np.ndarray) -> np.ndarray:
        """Group by the most likely count. The true count is unknown when it matters."""
        return np.searchsorted(GROUPS, p.argmax(axis=1) + 1, side="left")

    def recalibrate(self, height_m: Sequence[float], area_m2: Sequence[float], floors: Sequence[float], source: str,
                    one_group: bool = False) -> "FloorCounter":
        """The same model with ranges fitted to other buildings, for example 100 local ones."""
        p = self.probabilities(height_m, area_m2)
        score, g = 1 - p[np.arange(len(p)), as_class(floors)], self.group(p)
        if one_group:
            g = np.zeros(len(p), int)
        groups = [g == (0 if one_group else k) for k in range(len(GROUPS) + 1)]
        return replace(self, limits=tuple(conformal_quantile(score[m], self.miss) for m in groups), seen=tuple(int(m.sum()) for m in groups),
                       source=source, heights=(float(np.min(height_m)), float(np.max(height_m))))

    def adapt(self, height_m: Sequence[float], area_m2: Sequence[float], floors: Sequence[float], source: str) -> "FloorCounter":
        """Fit to a new city with a few dozen buildings: half of them give the local storey height, half the ranges.

        The halves must differ, or the promised coverage would be lost.
        """
        h, a, y = (np.asarray(v, float) for v in (height_m, area_m2, floors))
        trained_on = json.loads((FOLDER / "calibration.json").read_text(encoding="utf-8"))["storey_m"]
        local = replace(self, stretch=trained_on / float(np.median(h[::2] / y[::2])))
        return local.recalibrate(h[1::2], a[1::2], y[1::2], source, one_group=True)

    def ranges(self, height_m: Sequence[float], area_m2: Sequence[float]) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
        """(lowest, highest, most likely) count for many buildings. "More than TOP" has the highest count infinity."""
        p = self.probabilities(height_m, area_m2)
        inside = 1 - p <= np.array(self.limits)[self.group(p)][:, None]
        inside[np.arange(len(p)), p.argmax(axis=1)] = True             # the most likely count always stays
        low = inside.argmax(axis=1) + 1.0
        high = p.shape[1] - inside[:, ::-1].argmax(axis=1) + 0.0
        return low, np.where(high > TOP, np.inf, high), p.argmax(axis=1) + 1.0

    def answers(self, low: np.ndarray, high: np.ndarray, height_m: Sequence[float]) -> np.ndarray:
        """Is the range narrow enough to be an answer, and the height one that was calibrated?"""
        h = np.asarray(height_m, float)
        narrow = (high - low + 1 <= WIDEST) | (np.isinf(high) & (low > TOP - 1))
        return narrow & (h >= self.heights[0]) & (h <= self.heights[1])

    def count(self, height_m: float, area_m2: float) -> FloorRange:
        low, high, best = (v[0] for v in self.ranges([height_m], [area_m2]))
        likely = None if best > TOP else int(best)
        if not self.heights[0] <= height_m <= self.heights[1]:
            return FloorRange(None, None, likely, f"No building of {height_m:.0f} m was among the calibration buildings.")
        if not self.answers(np.array([low]), np.array([high]), [height_m])[0]:
            text = f"{low:.0f} floors or more" if math.isinf(high) else f"{low:.0f} to {high:.0f} floors"
            return FloorRange(None, None, likely, f"At this height, {text} are possible.")
        return FloorRange(int(low), None if math.isinf(high) else int(high), likely)

    def to_dict(self) -> Dict[str, object]:
        return {"groups_up_to": [*GROUPS, None], "limits": [None if math.isinf(w) else round(w, 6) for w in self.limits],
                "seen": list(self.seen), "heights": [round(h, 2) for h in self.heights], "miss": self.miss, "source": self.source,
                "stretch": round(self.stretch, 4)}


def by_storey_height(height_m: Sequence[float], storey_m: float = 3.0) -> np.ndarray:
    """The usual shortcut: height divided by a fixed storey height."""
    return np.maximum(np.rint(np.asarray(height_m, float) / storey_m), 1)
