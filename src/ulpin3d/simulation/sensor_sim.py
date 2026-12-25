"""Simulated surveys: what a sensor would report about a model whose true shape is known.

Every function takes a random generator, so a run can be repeated exactly.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional, Sequence, Tuple

import numpy as np
import trimesh

from ulpin3d.evidence.sigma_propagation import PositionError


@dataclass
class PointCloudData:
    points: np.ndarray        # (n, 3)
    intensities: np.ndarray   # (n,)
    provenance: str = "SYNTHETIC"


class SensorSimulator:
    """Scanner looking straight down from above."""

    def __init__(self, scan_resolution_m: float = 0.50, range_noise_sigma_m: float = 0.05, seed: int = 0):
        self.scan_resolution_m, self.range_noise_sigma = scan_resolution_m, range_noise_sigma_m
        self.rng = np.random.default_rng(seed)

    def render_lidar(self, mesh: trimesh.Trimesh) -> PointCloudData:
        """First hit of one ray per grid cell, with noise along the ray. Raises ValueError when nothing is hit."""
        (x0, y0, z0), (x1, y1, z1) = mesh.bounds
        step = self.scan_resolution_m
        x, y = (g.ravel() for g in np.meshgrid(np.arange(x0 - 2, x1 + 2, step), np.arange(y0 - 2, y1 + 2, step)))
        origins = np.column_stack([x, y, np.full(len(x), z1 + 300.0)])
        hits, _, _ = mesh.ray.intersects_location(origins, np.tile([0.0, 0.0, -1.0], (len(x), 1)), multiple_hits=False)
        if len(hits) == 0:
            raise ValueError("no ray hit the model")
        hits = hits + np.column_stack([np.zeros((len(hits), 2)), self.rng.normal(0, self.range_noise_sigma, len(hits))])
        return PointCloudData(np.round(hits, 3), np.full(len(hits), 128, np.uint8))


def survey_levels(levels: Sequence[float], sigma: float, datum_sigma: float, rng: np.random.Generator,
                  seen: float = 1.0) -> Tuple[List[float], float]:
    """Heights a survey would report, and the shift of its height reference. Each level is seen with probability `seen`."""
    shift = float(rng.normal(0, datum_sigma)) if datum_sigma else 0.0
    return [float(z + shift + rng.normal(0, sigma)) for z in levels if rng.random() < seen], shift


def survey_outline(corners: np.ndarray, error: PositionError, rng: np.random.Generator) -> np.ndarray:
    """Outline a survey would report. Each wall keeps its direction and moves by its own error; corners are where
    neighbouring walls meet. The whole outline then moves by the datum error."""
    p = np.asarray(corners, float)
    n = len(p)
    direction = np.roll(p, -1, axis=0) - p
    normal = np.column_stack([direction[:, 1], -direction[:, 0]]) / np.linalg.norm(direction, axis=1, keepdims=True)
    distance = np.einsum("ij,ij->i", normal, p) + rng.normal(0, error.xy, n)
    out = np.empty_like(p)
    for i in range(n):
        before, here = (i - 1) % n, i
        m = np.array([normal[before], normal[here]])
        out[i] = np.linalg.solve(m, [distance[before], distance[here]]) if abs(np.linalg.det(m)) > 1e-6 else p[i] + (
            distance[here] - normal[here] @ p[i]) * normal[here]
    return out + (rng.normal(0, error.datum_xy, 2) if error.datum_xy else 0.0)


def indoor_scan(levels: Sequence[float], rng: np.random.Generator, points_per_level: int = 400, noise: float = 0.02,
                clutter: float = 0.3, storey: Optional[float] = None) -> np.ndarray:
    """Points of a walk through a building: floors with noise, plus walls and furniture at random heights."""
    levels = list(levels)
    storey = storey or (float(np.median(np.diff(levels))) if len(levels) > 1 else 3.0)
    floors = np.concatenate([rng.normal(z, noise, points_per_level) for z in levels])
    other = rng.uniform(min(levels), max(levels) + storey, int(clutter * len(floors)))
    z = np.concatenate([floors, other])
    return np.column_stack([rng.uniform(0, 20, len(z)), rng.uniform(0, 15, len(z)), z])
