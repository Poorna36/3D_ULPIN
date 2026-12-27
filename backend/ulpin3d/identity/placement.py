"""Where a geometry sits on the map.

One rule for the whole project: in a stored geometry, x and y are metres east and north of the map anchor
(`origin` = longitude, latitude, ground height), and z is an absolute height. Without an anchor the geometry has no
place on the map. It can then be compared only with objects of the same building.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Dict, Optional, Sequence, Tuple

import numpy as np
import trimesh

Vector = Tuple[float, float, float]


@dataclass(frozen=True)
class Frame:
    """Coordinate frame of a geometry. Objects in different frames are never compared."""
    name: str
    origin: Vector = (0.0, 0.0, 0.0)

    @property
    def on_map(self) -> bool:
        return self.name.startswith("EPSG:")


def utm_epsg(lon: float, lat: float) -> int:
    """EPSG code of the WGS 84 / UTM zone that contains the point."""
    if not (-180 <= lon <= 180 and -80 <= lat <= 84):
        raise ValueError(f"({lon}, {lat}) is not a longitude and latitude covered by UTM")
    return (32600 if lat >= 0 else 32700) + min(int((lon + 180) // 6) + 1, 60)


@lru_cache(maxsize=256)
def _transformer(source: int, target: int):
    from pyproj import Transformer
    return Transformer.from_crs(f"EPSG:{source}", f"EPSG:{target}", always_xy=True)


@lru_cache(maxsize=4096)
def map_frame(lon: float, lat: float) -> Frame:
    epsg = utm_epsg(lon, lat)
    e, n = _transformer(4326, epsg).transform(lon, lat)
    return Frame(f"EPSG:{epsg}", (e, n, 0.0))


def frame_for(geo_anchor: Optional[Sequence[float]] = None, local_id: str = "") -> Frame:
    """Map frame when the place is known; otherwise a local frame named after the parcel and building."""
    if geo_anchor is None:
        return Frame(f"LOCAL:{local_id}")
    return map_frame(float(geo_anchor[0]), float(geo_anchor[1]))


def mesh_of(geometry: Dict[str, Any]) -> trimesh.Trimesh:
    """Triangle mesh of a stored geometry, in its own coordinates."""
    return trimesh.Trimesh(np.asarray(geometry["vertices"], dtype=np.float64),
                           np.asarray(geometry["faces"], dtype=np.int64), process=True)


def placed_mesh(geometry: Dict[str, Any]) -> trimesh.Trimesh:
    """Mesh in the coordinates of its frame, so that objects with different anchors can be compared."""
    mesh = mesh_of(geometry)
    if geometry.get("origin"):
        mesh.apply_translation(frame_for(geometry["origin"]).origin)
    return mesh


def geographic_box(geometry: Dict[str, Any]) -> Optional[Tuple[float, ...]]:
    """(min_lon, max_lon, min_lat, max_lat, min_h, max_h), or None when the geometry has no place on the map."""
    if not geometry.get("origin"):
        return None
    frame = frame_for(geometry["origin"])
    v = np.asarray(geometry["vertices"], dtype=float) + np.asarray(frame.origin)
    (x0, y0, z0), (x1, y1, z1) = v.min(axis=0), v.max(axis=0)
    lon, lat = _transformer(int(frame.name[5:]), 4326).transform([x0, x1, x0, x1], [y0, y0, y1, y1])
    return min(lon), max(lon), min(lat), max(lat), float(z0), float(z1)


def degrees(metres: float, lat: float) -> Tuple[float, float]:
    """A distance as degrees of longitude and latitude, rounded up a little. Used only to widen a search box."""
    return metres / (111_000 * max(math.cos(math.radians(lat)), 0.05)), metres / 110_000
