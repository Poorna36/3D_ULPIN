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


def scan_of_storeys(floors: Sequence[float], rng: np.random.Generator, storey: float = 3.0, slab: float = 0.15, noise: float = 0.02,
                    per_m2: float = 60.0, size: Tuple[float, float] = (20.0, 12.0), tables: float = 0.12, stairwell: float = 18.0) -> np.ndarray:
    """Points of a scan of all storeys from inside: floor, ceiling, walls, tables 75 cm high on a share of the floor, and the walls of a
    stairwell (`stairwell` metres around) that run through all storeys.

    `slab` is everything the scanner cannot see between a ceiling and the next floor, so 1 m stands for a suspended ceiling.
    """
    w, d = size
    parts = []
    for k, z in enumerate(floors):
        top = (floors[k + 1] if k + 1 < len(floors) else z + storey) - slab
        n = int(w * d * per_m2)
        flat = np.column_stack([rng.uniform(0, w, 2 * n), rng.uniform(0, d, 2 * n), np.repeat([z, top], n)])
        m = int(2 * (w + d) * (top - z) * per_m2)
        along = rng.uniform(0, 2 * (w + d), m)
        x = np.select([along < w, along < w + d, along < 2 * w + d], [along, w, along - w - d], 0.0)
        y = np.select([along < w, along < w + d, along < 2 * w + d], [0.0, along - w, d], along - 2 * w - d)
        t = int(n * tables)
        parts += [flat, np.column_stack([x, y, rng.uniform(z, top, m)]),
                  np.column_stack([rng.uniform(1, 1 + 0.35 * w, t), rng.uniform(1, 1 + 0.35 * d, t), np.full(t, z + 0.75)])]
    bottom, height = floors[0], floors[-1] + storey - slab - floors[0]
    m = int(stairwell * height * per_m2)
    parts.append(np.column_stack([rng.uniform(w - 3, w, m), rng.uniform(d - 6, d, m), bottom + rng.uniform(0, height, m)]))
    points = np.concatenate(parts)
    return points + rng.normal(0, noise, points.shape)
