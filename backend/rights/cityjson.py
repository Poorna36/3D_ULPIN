"""CityJSON 2.0 documents with real geometry."""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence

import numpy as np

SCALE = 0.001  # millimetres


class CityJSONWriter:
    """Collects city objects that share one vertex list, as the format requires."""

    def __init__(self, epsg: Optional[int] = None, title: Optional[str] = None):
        self._index: Dict[tuple, int] = {}
        self._objects: Dict[str, Any] = {}
        self._origin: Optional[np.ndarray] = None
        self._metadata: Dict[str, Any] = {}
        if epsg:
            self._metadata["referenceSystem"] = f"https://www.opengis.net/def/crs/EPSG/0/{epsg}"
        if title:
            self._metadata["title"] = title

    def _vertex(self, point: Sequence[float]) -> int:
        p = np.asarray(point, dtype=float)
        if self._origin is None:
            self._origin = np.floor(p)
        key = tuple(int(v) for v in np.rint((p - self._origin) / SCALE))
        return self._index.setdefault(key, len(self._index))

    def prism(self, ring: Sequence[Sequence[float]], z_min: float, z_max: float, lod: str = "1.2") -> Dict[str, Any]:
        """Solid from a horizontal outline and two heights. The outline may run either way round."""
        pts = [tuple(p[:2]) for p in ring]
        if pts[0] == pts[-1]:
            pts = pts[:-1]
        area = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) / 2
        if len(pts) < 3 or abs(area) < 1e-9 or z_max <= z_min:
            raise ValueError("an outline with an area and a positive height are needed")
        if area < 0:
            pts.reverse()
        low = [self._vertex((*p, z_min)) for p in pts]
        high = [self._vertex((*p, z_max)) for p in pts]
        n = len(pts)
        faces = [[low[::-1]], [high]] + [[[low[i], low[(i + 1) % n], high[(i + 1) % n], high[i]]] for i in range(n)]
        return {"type": "Solid", "lod": lod, "boundaries": [faces]}

    def triangles(self, vertices: np.ndarray, faces: np.ndarray, lod: str = "2") -> Dict[str, Any]:
        """Solid from a closed triangle mesh whose faces point outwards."""
        idx = [self._vertex(v) for v in vertices]
        shell = [[[idx[a], idx[b], idx[c]]] for a, b, c in faces if len({idx[a], idx[b], idx[c]}) == 3]
        return {"type": "Solid", "lod": lod, "boundaries": [shell]}

    def add(self, object_id: str, kind: str, attributes: Dict[str, Any], geometry: Optional[Dict[str, Any]] = None,
            parent: Optional[str] = None) -> None:
        obj: Dict[str, Any] = {"type": kind, "attributes": attributes}
        if geometry:
            obj["geometry"] = [geometry]
        if parent:
            obj["parents"] = [parent]
            self._objects[parent].setdefault("children", []).append(object_id)
        self._objects[object_id] = obj

    def document(self) -> Dict[str, Any]:
        origin = self._origin if self._origin is not None else np.zeros(3)
        doc: Dict[str, Any] = {
            "type": "CityJSON", "version": "2.0",
            "transform": {"scale": [SCALE] * 3, "translate": [float(v) for v in origin]},
            "CityObjects": self._objects, "vertices": [list(k) for k in self._index],
        }
        if self._metadata:
            doc["metadata"] = self._metadata
        return doc


def utm_epsg(lon: float, lat: float) -> int:
    """EPSG code of the WGS 84 / UTM zone that contains the point."""
    return (32600 if lat >= 0 else 32700) + int((lon + 180) // 6) + 1


def record_outline(record: Dict[str, Any]) -> Optional[tuple[int, List[tuple[float, float]]]]:
    """Recorded outline in metres with its EPSG code, or None when the record has no outline."""
    ring = record.get("footprint")
    if not ring or len(ring) < 3:
        return None
    from pyproj import Transformer
    epsg = utm_epsg(record["lon"], record["lat"])
    t = Transformer.from_crs("EPSG:4326", f"EPSG:{epsg}", always_xy=True)
    return epsg, [t.transform(x, y) for x, y in ring]


def export_record(record: Dict[str, Any], fmt: str) -> Dict[str, Any]:
    """Export a building record as `cityjson` or `ladm`. Contains only what the record holds.

    Raises LookupError when the record has no outline, because a shape would have to be invented.
    """
    found = record_outline(record)
    if found is None:
        raise LookupError("This record has no outline, so there is no geometry to export.")
    epsg, ring = found
    z0 = float(record.get("ground_elevation") or 0.0)
    height = abs(float(record["height"]))
    z0, z1 = (z0 - height, z0) if record.get("is_underground") else (z0, z0 + height)
    object_id = record.get("canonical_rid") or record["building_id"]
    source = (record.get("footprint_source") or {}).get("dataset", "not recorded")
    about = {"name": record["name"], "dataLabel": record.get("data_label"), "outlineSource": source,
             "heightDatum": "not recorded", "validationStatus": record.get("validation_status")}
    if fmt == "cityjson":
        w = CityJSONWriter(epsg=epsg, title=record["name"])
        w.add(object_id, "Building", {**about, "measuredHeight": height, "storeysAboveGround": record.get("floor_count")},
              w.prism(ring, z0, z1))
        return w.document()
    if fmt == "ladm":
        from shapely.geometry import Polygon
        area = Polygon(ring).area
        return {"note": "Follows the class names of ISO 19152 (LADM). Not a certified encoding.",
                "LA_BAUnit": {"uID": object_id, "name": record["name"]},
                "LA_SpatialUnit": {"suID": object_id, "dimension": "3D", "referenceSystem": f"EPSG:{epsg}",
                                   "outline": [[round(x, 3), round(y, 3)] for x, y in ring], "zRange": [z0, z1],
                                   "area_m2": round(area, 2), "volume_m3": round(area * height, 1)},
                "LA_RRR": [], "source": about}
    raise ValueError(f"unknown format {fmt!r}: use cityjson or ladm")
