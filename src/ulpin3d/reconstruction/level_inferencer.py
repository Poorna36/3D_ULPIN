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
        for k in found:
            near = z[np.abs(z - (edges[k] + edges[k + 1]) / 2) <= 2 * bin_size]
            n = len(near)
            sigma = math.hypot(float(np.std(near, ddof=1)) / math.sqrt(n), sensor_sigma) if n >= n_min else None
            peaks.append(CandidatePeak(round(float(near.mean()), 3), float(counts[k]), n, sigma))
        return peaks
