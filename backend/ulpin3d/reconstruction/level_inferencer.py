"""H2: find storey levels in a point cloud.

This module only says where levels are and how sure that is. Whether they agree with the plan is decided in
`validation/t3_reconciliation.py`.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import List, Optional

import numpy as np
from scipy.signal import find_peaks


@dataclass
class CandidatePeak:
    z: float                         # height of the level
    density: float                   # points in the fullest height bin
    n_points: int
    sigma: Optional[float] = None    # standard error of the height; None when there are too few points


class LevelInferencer:

    @staticmethod
    def extract_peaks(cloud: np.ndarray, axis: int = 2, bin_size: float = 0.05, min_density: int = 10,
                      prominence: Optional[float] = None, sensor_sigma: float = 0.0, n_min: int = 15) -> List[CandidatePeak]:
        """Heights where many points lie: floors and ceilings.

        The standard error combines the scatter of the points with `sensor_sigma`, the part of the sensor error that
        does not average out. A level with fewer than `n_min` points is reported without an error, so nothing can be
        proven with it.
        """
        if len(cloud) == 0:
            return []
        z = np.asarray(cloud, float)[:, axis]
        if np.ptp(z) == 0:
            return []
        edges = np.arange(z.min() - 3 * bin_size, z.max() + 4 * bin_size, bin_size)
        counts, edges = np.histogram(z, bins=edges)
        found, _ = find_peaks(counts, height=min_density, prominence=prominence or 0.5 * min_density)
        peaks = []
        # Points further away than the noise belong to something else, such as the ceiling on the other side of a thin slab.
        reach = min(2 * bin_size, max(bin_size, 3 * sensor_sigma)) if sensor_sigma else 2 * bin_size
        for k in found:
            near = z[np.abs(z - (edges[k] + edges[k + 1]) / 2) <= reach]
            near = z[np.abs(z - np.median(near)) <= reach]
            n = len(near)
            sigma = math.hypot(float(np.std(near, ddof=1)) / math.sqrt(n), sensor_sigma) if n >= n_min else None
            peaks.append(CandidatePeak(round(float(near.mean()), 3), float(counts[k]), n, sigma))
        return peaks


# ---------------------------------------------------------------- which of the levels are floors?
MAX_POINTS = 3_000_000
THIN_M = 0.35                # two levels this close are the two sides of a slab
EMPTY = 0.5                  # a gap with fewer points than this share of the usual wall points is hidden from the scanner, apart from stairs
WIDE = 0.25                  # a floor covers at least this share of the widest level; tables and landings do not
ROOM = 0.8                   # tables never cover this much of the widest level
WHOLE = 0.4                  # the widest level has to cover this share of the scan, or it is not the inside of one building


@dataclass
class Level:
    z: float
    sigma: Optional[float]
    n_points: int
    coverage: float              # share of the scanned area, seen from above
    kind: str                    # floor, or other: a ceiling, tables, the roof


@dataclass
class Storeys:
    levels: List[Level]
    reason: str = ""             # why no floor is named

    @property
    def floors(self) -> List[Level]:
        return [v for v in self.levels if v.kind == "floor"]


def find_storeys(points: np.ndarray, sensor_sigma: float) -> Storeys:
    """Floors in a scan of the inside of one building. `points` is (n, 3) in metres with z upwards.

    A scan shows walls between a floor and its ceiling, but nothing between a ceiling and the next floor. So a level is a floor when it
    is the lowest one or when the gap below it is hidden or only as thick as a slab. That also works with suspended ceilings. When the scan
    is too noisy to separate the two sides of a slab, the floor is reported without an error, so nothing can be proven with it.
    """
    points = np.asarray(points, float)
    if len(points) > MAX_POINTS:
        points = points[np.linspace(0, len(points) - 1, MAX_POINTS).astype(int)]
    if len(points) < 1000:
        return Storeys([], f"The scan has only {len(points)} points.")
    z = points[:, 2]
    bins = np.histogram(z, bins=np.arange(z.min(), z.max() + 0.1, 0.05))[0]
    usual = float(np.median(bins))
    strong = max(10, int(3 * usual))
    peaks = LevelInferencer.extract_peaks(points, min_density=strong, prominence=strong, sensor_sigma=sensor_sigma)
    cells = np.unique(np.floor(points[:, :2]).astype(np.int64), axis=0)
    cover = [len(np.unique(np.floor(points[np.abs(z - p.z) <= 0.1][:, :2]).astype(np.int64), axis=0)) / len(cells) for p in peaks]
    if not peaks or max(cover) < WHOLE:
        return Storeys([], "No level covers most of the scan. It has to show the inside of one building, with z pointing upwards.")
    wide = [(p, c) for p, c in zip(peaks, cover) if c >= WIDE * max(cover)]

    def hidden(low: float, high: float) -> bool:
        quarter = (high - low) / 4
        points_per_bin = np.count_nonzero((z > low + quarter) & (z < high - quarter)) / (high - low) * 2 * 0.05
        return high - low <= THIN_M or points_per_bin < EMPTY * usual

    gaps = [hidden(a.z, b.z) for (a, _), (b, _) in zip(wide, wide[1:])]
    levels: List[Level] = []
    for k, (p, c) in enumerate(wide):
        floor, sigma = k == 0 or gaps[k - 1], p.sigma
        if not floor and k < len(gaps) and not gaps[k] and c >= ROOM * max(cover):
            floor, sigma = True, None            # rooms above and below: a thin slab whose two sides run together in the noise
        if floor and k == len(wide) - 1 and np.count_nonzero((z > p.z + 0.3) & (z < p.z + 1.8)) / 30 < EMPTY * usual:
            floor = False                        # nothing stands on it: the roof
        levels.append(Level(p.z, None if sigma is None else round(sigma, 4), p.n_points, round(c, 2), "floor" if floor else "other"))
    if usual < 1:
        return Storeys(levels, "The scan shows no walls, so floors and ceilings cannot be told apart.")
    return Storeys(levels)


def read_heights(file) -> np.ndarray:
    """At most MAX_POINTS points of a LAS or LAZ file, spread evenly over it, without loading all of it."""
    import laspy
    with laspy.open(file) as las:
        step = max(1, -(-las.header.point_count // MAX_POINTS))
        parts, start = [], 0
        for chunk in las.chunk_iterator(2_000_000):
            pick = slice(-start % step, None, step)
            parts.append(np.column_stack([np.asarray(chunk.x)[pick], np.asarray(chunk.y)[pick], np.asarray(chunk.z)[pick]]))
            start += len(chunk)
    return np.concatenate(parts) if parts else np.zeros((0, 3))
