"""Coordinate systems: what a coordinate refers to, and what changing it costs in accuracy."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, Optional, Tuple

import pyproj

from ulpin3d.identity.placement import utm_epsg

# Zones of the Indian legacy datum (Kalianpur 1975, Everest ellipsoid). Their areas come from the EPSG register.
LEGACY_ZONES: Dict[int, str] = {24378: "I", 24379: "IIa", 24380: "IIb", 24381: "IIIa", 24383: "IVa"}
LEGACY_SIGMA_M = 22.0       # accuracy the EPSG register gives for the conversion to WGS 84


@dataclass(frozen=True)
class TransformResult:
    target_coords: Tuple[float, float, float]
    source_crs: str
    target_crs: str
    roundtrip_residual_m: float          # numerical check only: a small value says nothing about the datum
    sigma_m: Optional[float]             # accuracy of the conversion from the EPSG register; None when it gives none


class DatumTransformer:

    @staticmethod
    def transform_point(x: float, y: float, z: float, source_epsg: str = "EPSG:4326",
                        target_epsg: str = "EPSG:32643") -> TransformResult:
        """Convert one point. Coordinates are always x = longitude or easting, y = latitude or northing."""
        forward = pyproj.Transformer.from_crs(source_epsg, target_epsg, always_xy=True)
        back = pyproj.Transformer.from_crs(target_epsg, source_epsg, always_xy=True)
        tx, ty, tz = forward.transform(x, y, z)
        rx, ry, rz = back.transform(tx, ty, tz)
        if not all(map(math.isfinite, (tx, ty, tz))):
            raise ValueError(f"({x}, {y}) cannot be converted from {source_epsg} to {target_epsg}")
        degrees = pyproj.CRS(source_epsg).is_geographic
        scale = (111_320 * math.cos(math.radians(y)), 110_540) if degrees else (1.0, 1.0)
        residual = math.hypot((rx - x) * scale[0], (ry - y) * scale[1], rz - z)
        accuracy = forward.accuracy
        return TransformResult((round(tx, 4), round(ty, 4), round(tz, 4)), source_epsg, target_epsg, round(residual, 6),
                               float(accuracy) if accuracy is not None and accuracy >= 0 else None)


def legacy_zone(lon: float, lat: float) -> int:
    """EPSG code of the legacy Indian map zone for a place. Raises ValueError outside all zones."""
    for code in LEGACY_ZONES:
        area = pyproj.CRS(code).area_of_use
        if area.south <= lat <= area.north and area.west <= lon <= area.east:
            return code
    raise ValueError(f"no legacy zone covers longitude {lon}, latitude {lat}")


__all__ = ["DatumTransformer", "LEGACY_SIGMA_M", "LEGACY_ZONES", "TransformResult", "legacy_zone", "utm_epsg"]
