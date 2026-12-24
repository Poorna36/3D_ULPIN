"""
LiDAR Point Cloud Reader — LAS / LAZ → PointCloudData (numpy structured array)
Conforms to docs/archive/implementation_plan.md Phase 1.5.

Every read operation attaches a ProvenanceRecord.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional, Tuple

import numpy as np

from ulpin3d.evidence.provenance import ProvenanceRecord, LedgerStore


# ---------------------------------------------------------------------------
# PointCloudData — canonical output from any LiDAR reader path
# ---------------------------------------------------------------------------
@dataclass
class PointCloudData:
    """
    Standardised container for a 3D point cloud consumed by the pipeline.

    Attributes
    ----------
    points      : np.ndarray, shape (N, 3) — X, Y, Z in CRS units
    intensities : np.ndarray, shape (N,)   — reflectivity / return intensity
    provenance  : str                      — VALID_PROVENANCE_TAGS member
    crs         : str                      — CRS of the XY coordinates
    point_count : int                      — cached N
    """
    points: np.ndarray          # shape (N, 3) float64
    intensities: np.ndarray     # shape (N,)   uint8 or float32
    provenance: str = "SYNTHETIC"
    crs: str = "UNKNOWN"

    @property
    def point_count(self) -> int:
        return int(self.points.shape[0])

    def bounding_box(self) -> Tuple[np.ndarray, np.ndarray]:
        """Returns (min_xyz, max_xyz) each shape (3,)."""
        return self.points.min(axis=0), self.points.max(axis=0)


# ---------------------------------------------------------------------------
# LidarReader
# ---------------------------------------------------------------------------
class LidarReader:
    """
    Reads LAS (1.0–1.4) and LAZ files, returning a PointCloudData.

    Dependency: `pip install laspy[lazrs]`
    """

    def __init__(self, ledger: Optional[LedgerStore] = None) -> None:
        self.ledger = ledger

    def read(
        self,
        path: str,
        source_id: str,
        data_provenance: str,
        license: str = "UNKNOWN",
        notes: str = "",
        crs: Optional[str] = None,
        accuracy_sigma_m: Optional[float] = None,
    ) -> Tuple[PointCloudData, ProvenanceRecord]:
        """
        Read a .las or .laz file into PointCloudData.

        Parameters
        ----------
        path              : absolute or relative path to the LAS/LAZ file
        source_id         : unique identifier for the provenance ledger
        data_provenance   : 'REAL', 'SYNTHETIC', 'REAL-FOREIGN', etc.
        license           : SPDX licence string
        notes             : free-text note (flight date, sensor, altitude, etc.)
        crs               : coordinate system of x and y; needed only when the file does not name one
        accuracy_sigma_m  : 1-sigma positional accuracy; None if unknown

        Returns
        -------
        (PointCloudData, ProvenanceRecord)
        """
        if not os.path.exists(path):
            raise FileNotFoundError(f"LAS/LAZ file not found: {path}")

        ext = os.path.splitext(path)[1].lower()
        if ext not in (".las", ".laz"):
            raise ValueError(f"Unsupported extension '{ext}'. Expected .las or .laz")

        pc_data = self._read_laspy(path, data_provenance, crs)
        crs = pc_data.crs

        # Estimate resolution from point spacing (average NN distance in XY)
        resolution_m = _estimate_resolution(pc_data.points)

        record = ProvenanceRecord(
            source_id=source_id,
            file_path=os.path.abspath(path),
            data_provenance=data_provenance,
            crs=crs,
            datum="WGS84",
            resolution_m=resolution_m,
            accuracy_sigma_m=accuracy_sigma_m,
            license=license,
            download_ts=_now_iso(),
            notes=notes,
        )

        if self.ledger:
            self.ledger.log(record)

        return pc_data, record

    # ------------------------------------------------------------------
    # Backend: laspy (preferred)
    # ------------------------------------------------------------------
    @staticmethod
    def _read_laspy(
        path: str, data_provenance: str, crs: Optional[str]
    ) -> PointCloudData:
        import laspy

        las = laspy.read(path)
        named = las.header.parse_crs()
        crs = named.to_string() if named else crs
        if not crs:
            raise ValueError("the file names no coordinate system; pass crs")
        x = np.array(las.x, dtype=np.float64)
        y = np.array(las.y, dtype=np.float64)
        z = np.array(las.z, dtype=np.float64)

        points = np.column_stack([x, y, z])

        try:
            intensities = np.array(las.intensity, dtype=np.float32)
        except Exception:
            intensities = np.zeros(len(x), dtype=np.float32)

        return PointCloudData(
            points=points,
            intensities=intensities,
            provenance=data_provenance,
            crs=crs,
        )


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _estimate_resolution(points: np.ndarray) -> Optional[float]:
    """Point spacing: median distance to the nearest neighbour, seen from above, for up to 1,000 points."""
    if len(points) < 2:
        return None
    from scipy.spatial import cKDTree
    xy = points[:, :2]
    some = np.random.default_rng(0).choice(len(xy), size=min(1000, len(xy)), replace=False)
    return round(float(np.median(cKDTree(xy).query(xy[some], k=2)[0][:, 1])), 4)


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()
