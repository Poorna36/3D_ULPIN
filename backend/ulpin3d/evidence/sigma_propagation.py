"""Measurement errors: how they are recorded, passed on and combined."""
from __future__ import annotations

import math
from dataclasses import asdict, dataclass
from typing import Any, Dict, Optional, Union

import numpy as np


def propagate_sigma(cov_in: np.ndarray, jacobian: np.ndarray) -> np.ndarray:
    """Covariance after a linear step: J · Σ · Jᵀ (law of propagation of uncertainty)."""
    j, cov = np.atleast_2d(jacobian), np.atleast_2d(cov_in)
    if j.shape[1] != cov.shape[0]:
        raise ValueError(f"Jacobian has {j.shape[1]} columns, covariance has {cov.shape[0]} rows")
    return j @ cov @ j.T


def combined_sigma(sigma_expected: Union[float, np.ndarray], sigma_observed: Union[float, np.ndarray]) -> float:
    """Standard error of a difference of two independent values."""
    return float(math.hypot(np.linalg.norm(sigma_expected), np.linalg.norm(sigma_observed)))


@dataclass(frozen=True)
class PositionError:
    """Standard errors of a geometry, in metres. None means unknown, 0 means exact.

    `xy` and `z` are the errors of a single wall or floor. `datum_xy` and `datum_z` move the whole survey at once:
    they cancel between two objects of the same survey, and measuring more points does not reduce them.
    """
    xy: Optional[float] = None
    z: Optional[float] = None
    datum_xy: Optional[float] = None
    datum_z: Optional[float] = None
    source: str = ""

    @classmethod
    def from_dict(cls, data: Optional[Dict[str, Any]]) -> "PositionError":
        d = data or {}
        values = [None if d.get(k) is None else float(d[k]) for k in ("xy", "z", "datum_xy", "datum_z")]
        if any(v is not None and v < 0 for v in values):
            raise ValueError("a standard error cannot be negative")
        return cls(*values, str(d.get("source") or ""))

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @property
    def exact(self) -> bool:
        return self.xy == self.z == self.datum_xy == self.datum_z == 0

    def face(self, vertical: bool) -> Optional[float]:
        """Error of one floor or wall relative to the rest of the survey."""
        return self.z if vertical else self.xy

    def datum(self, vertical: bool) -> Optional[float]:
        return self.datum_z if vertical else self.datum_xy

    def place(self, vertical: bool) -> Optional[float]:
        """Error of the place of one floor or wall on the map."""
        parts = (self.face(vertical), self.datum(vertical))
        return None if None in parts else math.hypot(*parts)

    def between(self, other: "PositionError", vertical: bool) -> Optional[float]:
        """Standard error of the distance between a face of this geometry and a face of another one."""
        same_survey = bool(self.source) and self.source == other.source
        parts = [self.face(vertical), other.face(vertical)]
        if not same_survey:
            parts += [self.datum(vertical), other.datum(vertical)]
        return None if None in parts else math.hypot(*parts)


EXACT = PositionError(0.0, 0.0, 0.0, 0.0, "exact design model")
