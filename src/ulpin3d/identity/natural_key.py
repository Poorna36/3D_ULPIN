"""Natural key: a fingerprint that anyone can recompute from the shape and place of an object.

Version 2 fixes three faults of version 1, which hashed raw triangles in local coordinates:

* It hashes flat faces and true corners, so the same solid always gives the same key, however it is cut into
  triangles.
* It hashes map coordinates, so identical flats in two buildings get different keys.
* It stores a small grid shift with the key. The shift keeps every corner away from the edges of its grid cell, so a
  new survey with a normal error falls into the same cells and gives the same key. The idea comes from "secure
  sketches" in cryptography (Dodis et al. 2008); here nothing is secret.

`margin_m` is a guarantee: if no corner moves by more than this, the key does not change.
"""
from __future__ import annotations

import base64
import hashlib
from dataclasses import dataclass
from typing import Any, Dict, Optional, Tuple

import numpy as np
import trimesh
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

from ulpin3d.identity.placement import Vector, frame_for
from ulpin3d.identity.spatial_address import morton_encode_3d

CELL_M = 0.5            # grid cell; experiment E2 compares sizes
FLAT_DEG = 0.5          # neighbouring triangles within this angle belong to one flat face
LOCATOR_CELL_M = 5.0
_HALF_RANGE = LOCATOR_CELL_M * 2 ** 20


@dataclass(frozen=True)
class NaturalKey:
    digest: str
    locator: str
    interior_point: Vector
    frame: str
    cell_m: float
    shift: Vector
    margin_m: float
    version: int = 2

    def parameters(self) -> Dict[str, Any]:
        """What a later survey needs to recompute this key."""
        return {"version": self.version, "frame": self.frame, "cell_m": self.cell_m, "shift": list(self.shift),
                "margin_m": self.margin_m}


def flat_faces(mesh: trimesh.Trimesh) -> Tuple[np.ndarray, list]:
    """True corners of a solid, and for each flat face the indices of its corners.

    A vertex is a corner when at least three flat faces meet there. Points that only subdivide an edge or a face
    are dropped.
    """
    m = trimesh.Trimesh(np.round(mesh.vertices, 6), mesh.faces, process=True)
    m.update_faces(m.nondegenerate_faces())
    if len(m.faces) == 0:
        raise ValueError("the solid has no faces")
    pairs = m.face_adjacency[m.face_adjacency_angles < np.radians(FLAT_DEG)]
    n = len(m.faces)
    graph = coo_matrix((np.ones(len(pairs)), (pairs[:, 0], pairs[:, 1])), shape=(n, n)) if len(pairs) else coo_matrix((n, n))
    count, label = connected_components(graph, directed=False)
    touching: Dict[int, set] = {}
    for face, group in zip(m.faces, label):
        for v in face:
            touching.setdefault(int(v), set()).add(int(group))
    corners = sorted(v for v, groups in touching.items() if len(groups) >= 3)
    index = {v: i for i, v in enumerate(corners)}
    faces = [[] for _ in range(count)]
    for v in corners:
        for group in touching[v]:
            faces[group].append(index[v])
    if len(corners) < 4:
        raise ValueError("the solid has fewer than four corners")
    return np.asarray(m.vertices)[corners], faces


def best_shift(points: np.ndarray, cell: float) -> Tuple[Vector, float]:
    """Grid shift that keeps all points as far as possible from cell edges, and the distance it guarantees."""
    shift, margin = [], cell / 2
    for axis in range(3):
        r = np.unique(np.round(np.mod(points[:, axis], cell), 6))
        gaps = np.diff(np.append(r, r[0] + cell))
        k = int(np.argmax(gaps))
        shift.append(round(float(-(r[k] + gaps[k] / 2) % cell), 4))
        margin = min(margin, float(gaps[k]) / 2)
    return (shift[0], shift[1], shift[2]), round(max(margin - 0.0001, 0.0), 4)


def compute_interior_point(mesh: trimesh.Trimesh) -> Vector:
    """Point that is certainly inside a closed solid: the deepest point of a horizontal cut at a clear height."""
    from manifold3d import Manifold, Mesh
    from shapely.geometry import Polygon
    from shapely.ops import polylabel, unary_union

    if not mesh.is_watertight:
        raise ValueError("an interior point needs a closed solid")
    base = mesh.bounds[0]
    heights = np.unique(np.round(mesh.vertices[:, 2] - base[2], 6))
    k = int(np.argmax(np.diff(heights)))
    z = float(heights[k] + heights[k + 1]) / 2
    solid = Manifold(Mesh(vert_properties=np.asarray(mesh.vertices - base, dtype=np.float32),
                          tri_verts=np.asarray(mesh.faces, dtype=np.uint32)))
    rings = [np.asarray(r) for r in solid.slice(z).to_polygons() if len(r) >= 3]
    area = [0.5 * float(np.sum(r[:, 0] * np.roll(r[:, 1], -1) - np.roll(r[:, 0], -1) * r[:, 1])) for r in rings]
    cut = unary_union([Polygon(r).buffer(0) for r, a in zip(rings, area) if a > 0])
    holes = [Polygon(r).buffer(0) for r, a in zip(rings, area) if a < 0]
    if holes:
        cut = cut.difference(unary_union(holes))
    if cut.is_empty:
        raise ValueError("the solid has no interior at its clear height")
    part = max(getattr(cut, "geoms", [cut]), key=lambda g: g.area)
    p = polylabel(part, tolerance=0.01)
    return round(p.x + base[0], 3), round(p.y + base[1], 3), round(z + base[2], 3)


def compute_nk(mesh: trimesh.Trimesh, cls: str = "U", geo_anchor: Optional[Vector] = None, local_id: str = "",
               stored: Optional[Dict[str, Any]] = None, cell_m: float = CELL_M) -> NaturalKey:
    """Natural key of a closed solid.

    Without `stored`, the best grid shift is chosen: this is a registration. With `stored` (the `parameters()` of a
    registered key), the same grid is used, so a new survey can be compared with the registered key.
    """
    frame = frame_for(geo_anchor, local_id)
    corners, faces = flat_faces(mesh)
    points = corners + np.asarray(frame.origin)
    if stored:
        cell_m, shift, margin = float(stored["cell_m"]), tuple(stored["shift"]), float(stored["margin_m"])
    else:
        shift, margin = best_shift(points, cell_m)
    cells = np.floor((points + np.asarray(shift)) / cell_m).astype(np.int64)
    shape = sorted(tuple(sorted({tuple(int(c) for c in cells[i]) for i in face})) for face in faces if len(face) >= 3)
    text = f"NK2|{cls}|{frame.name}|{cell_m:.3f}|{shift[0]:.4f},{shift[1]:.4f},{shift[2]:.4f}|{shape}"
    digest = base64.b32encode(hashlib.sha256(text.encode()).digest())[:16].decode()
    inside = compute_interior_point(mesh)
    offset = 0.0 if frame.on_map else _HALF_RANGE
    x, y, z = np.asarray(inside) + np.asarray(frame.origin)
    code = morton_encode_3d(x + offset, y + offset, z + 1000.0, cell_size_m=LOCATOR_CELL_M)
    return NaturalKey(digest, f"M3D{code:016X}", inside, frame.name, cell_m, shift, margin)
