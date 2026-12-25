"""Closed solids: overlap, thickness and crossing faces.

All calculations run in double precision relative to a local origin, so map coordinates of millions of metres keep
their millimetres.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List

import numpy as np
import trimesh
from manifold3d import Manifold, Mesh64
from shapely.geometry import Polygon

NOISE_M3 = 1e-6      # overlaps smaller than a cubic centimetre are rounding noise


class SolidError(ValueError):
    """The shape is not a closed solid, so a volume question has no answer."""


@dataclass(frozen=True)
class Overlap:
    volume: float                 # cubic metres
    thickness: float              # how far one solid reaches into the other, in metres
    vertical: bool = False        # the solids overlap mainly in height


def to_solid(mesh: trimesh.Trimesh, origin: np.ndarray) -> Manifold:
    """Exact solid from a triangle mesh, or SolidError. Faces that all point inwards are turned round."""
    m = trimesh.Trimesh(np.asarray(mesh.vertices, dtype=np.float64) - origin, mesh.faces, process=True)
    if not m.is_watertight or not m.is_winding_consistent:
        raise SolidError("the shape is not a closed solid")
    faces = np.asarray(m.faces[:, ::-1] if m.volume < 0 else m.faces, dtype=np.uint64)
    solid = Manifold(Mesh64(vert_properties=np.asarray(m.vertices, dtype=np.float64), tri_verts=faces))
    if solid.is_empty() or solid.volume() <= 0:
        raise SolidError("the shape encloses no volume")
    return solid


def _thickest(volume: float, parts: List[Manifold]) -> Overlap:
    """Overlap whose thickness is the smallest distance between two parallel planes around its thickest part."""
    best, vertical = 0.0, False
    for part in parts:
        if part.volume() <= NOISE_M3:
            continue
        try:
            hull = trimesh.convex.convex_hull(np.asarray(part.to_mesh64().vert_properties)[:, :3])
        except Exception:  # flat or almost flat
            continue
        along = hull.face_normals @ np.asarray(hull.vertices).T
        width = along.max(axis=1) - along.min(axis=1)
        k = int(np.argmin(width))
        if width[k] > best:
            best, vertical = float(width[k]), bool(abs(hull.face_normals[k][2]) > 0.7)
    return Overlap(volume, best, vertical)


def boxes_apart(a: trimesh.Trimesh, b: trimesh.Trimesh, gap: float = 0.0) -> bool:
    return bool(np.any(a.bounds[1] + gap <= b.bounds[0]) or np.any(b.bounds[1] + gap <= a.bounds[0]))


def overlap(a: trimesh.Trimesh, b: trimesh.Trimesh) -> Overlap:
    """Common volume of two solids, and the thickness of its thickest part."""
    origin = np.minimum(a.bounds[0], b.bounds[0])
    first, second = to_solid(a, origin), to_solid(b, origin)
    if boxes_apart(a, b):
        return Overlap(0.0, 0.0)
    common = first ^ second
    volume = common.volume()
    if volume <= NOISE_M3:
        return Overlap(0.0, 0.0)
    return _thickest(volume, common.decompose())


def gap(a: trimesh.Trimesh, b: trimesh.Trimesh, search: float = 5.0) -> Overlap:
    """Distance between two solids that do not overlap, as a negative thickness. Larger gaps are reported as `search`."""
    origin = np.minimum(a.bounds[0], b.bounds[0])
    distance = to_solid(a, origin).min_gap(to_solid(b, origin), search)
    beside = np.maximum(a.bounds[0], b.bounds[0])[:2] < np.minimum(a.bounds[1], b.bounds[1])[:2] - 1e-6
    return Overlap(0.0, -float(distance), bool(beside.all()))


def outside_volume(child: trimesh.Trimesh, parent: trimesh.Trimesh) -> Overlap:
    """Part of `child` that lies outside `parent`."""
    origin = np.minimum(child.bounds[0], parent.bounds[0])
    rest = to_solid(child, origin) - to_solid(parent, origin)
    return _thickest(rest.volume(), rest.decompose()) if rest.volume() > NOISE_M3 else Overlap(0.0, 0.0)


def union_volume(solids: List[trimesh.Trimesh]) -> float:
    """Volume covered by several solids, counting shared space once."""
    origin = np.min([s.bounds[0] for s in solids], axis=0)
    total = Manifold()
    for s in solids:
        total = total + to_solid(s, origin)
    return total.volume()


def crossing_faces(mesh: trimesh.Trimesh, eps: float = 1e-7) -> int:
    """Number of triangle pairs that pass through each other or lie on top of each other.

    A mesh can be closed and still cross itself, and then its volume means nothing. Triangles that only touch are
    not counted.
    """
    m = trimesh.Trimesh(mesh.vertices - mesh.bounds[0], mesh.faces, process=True)
    m.update_faces(m.nondegenerate_faces())
    tri, faces, normal = np.asarray(m.triangles), np.asarray(m.faces), np.asarray(m.face_normals)
    low, high = tri.min(axis=1), tri.max(axis=1)
    found = 0
    for i in range(len(tri) - 1):
        near = i + 1 + np.flatnonzero(np.all(low[i + 1:] <= high[i] + eps, axis=1) & np.all(high[i + 1:] >= low[i] - eps, axis=1))
        for j in near:
            shared = set(faces[i]) & set(faces[j])
            if np.linalg.norm(np.cross(normal[i], normal[j])) < 1e-9:
                if abs(np.dot(normal[i], tri[j][0] - tri[i][0])) < 1e-6:
                    found += _flat_overlap(tri[i], tri[j], normal[i])
            elif len(shared) < 2:
                found += _crosses(tri[i], tri[j], faces[i], faces[j], shared, eps) or _crosses(tri[j], tri[i], faces[j], faces[i], shared, eps)
    return int(found)


def _crosses(a: np.ndarray, b: np.ndarray, ia: np.ndarray, ib: np.ndarray, shared: set, eps: float) -> bool:
    """Does an edge of triangle `a` pass through the inside of triangle `b`?"""
    e1, e2 = b[1] - b[0], b[2] - b[0]
    for k in range(3):
        if ia[k] in shared or ia[(k + 1) % 3] in shared:
            continue
        start, step = a[k], a[(k + 1) % 3] - a[k]
        p = np.cross(step, e2)
        det = float(np.dot(e1, p))
        if abs(det) < 1e-14:
            continue
        s = start - b[0]
        u = float(np.dot(s, p)) / det
        q = np.cross(s, e1)
        v, t = float(np.dot(step, q)) / det, float(np.dot(e2, q)) / det
        if u > eps and v > eps and u + v < 1 - eps and eps < t < 1 - eps:
            return True
    return False


def _flat_overlap(a: np.ndarray, b: np.ndarray, normal: np.ndarray) -> bool:
    drop = int(np.argmax(np.abs(normal)))
    keep = [k for k in range(3) if k != drop]
    first, second = Polygon(a[:, keep]), Polygon(b[:, keep])
    return first.intersection(second).area > 1e-6


def footprint(mesh: trimesh.Trimesh) -> Polygon:
    """Outline of a closed solid seen from above. Of several separate parts, the largest."""
    origin = mesh.bounds[0]
    rings = [Polygon(np.asarray(r)[:, :2] + origin[:2]) for r in to_solid(mesh, origin).project().to_polygons() if len(r) >= 3]
    outer = [r for r in rings if r.exterior.is_ccw]
    holes = [r for r in rings if not r.exterior.is_ccw]
    if not outer:
        raise SolidError("the shape has no outline from above")
    shape = max(outer, key=lambda r: r.area)
    inside = [h.exterior.coords for h in holes if shape.contains(h.representative_point())]
    return Polygon(shape.exterior.coords, inside).simplify(0.001)
