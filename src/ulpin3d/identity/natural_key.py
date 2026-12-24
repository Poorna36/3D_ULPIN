"""Natural key: a fingerprint that anyone can recompute from the shape and place of an object.

Four rules make it stable:

* It hashes true corners, so the same solid always gives the same key, however it is cut into triangles.
* It hashes map coordinates, so identical flats in two buildings get different keys.
* It ignores small details, because drawings contain steps of a centimetre that no survey can reproduce. The limit, between 5
  and 50 cm, is chosen where the shape has no detail of about that size, and stored with the key.
* It stores where each corner sits inside its grid cell. A new survey is corrected by these offsets before it is rounded, so it
  falls into the same cells as long as no corner has moved by half a cell. This is the code-offset construction known from
  "secure sketches" (Dodis et al. 2008); here nothing is secret.

Each corner may therefore move by almost half a cell, however many corners there are. Version 1 of the key hashed raw triangles and changed with any noise.
Version 2 stored one common shift for the whole object, so its margin shrank with every additional corner. Experiment E2
compares all of them on real flats.
"""
from __future__ import annotations

import base64
import hashlib
from dataclasses import dataclass
from typing import Any, Dict, Optional, Tuple

import numpy as np
import trimesh
from scipy.optimize import linear_sum_assignment
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from shapely.geometry import LineString

from ulpin3d.identity.placement import Vector, frame_for
from ulpin3d.identity.spatial_address import morton_encode_3d
from ulpin3d.solids import footprint

CELL_M = 0.5            # grid cell; a real change of less than half a cell does not change the key (experiment E2)
DETAILS_M = np.round(np.arange(0.05, 0.501, 0.01), 2)       # possible limits for ignored details
VERSION = 3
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
    detail_m: float                      # steps and kinks smaller than this are ignored
    kind: str                            # "upright" (outline and two heights) or "corners" (any other solid)
    offsets: Tuple[Tuple[float, ...], ...]     # where the corners sit inside their cells, in the order of the outline

    @property
    def margin_m(self) -> float:
        """How far each corner may move along an axis. The key also needs the survey to find the same corners, so this is a
        tolerance, not a guarantee; experiment E2 measures how often the key survives."""
        return self.cell_m / 2

    def parameters(self) -> Dict[str, Any]:
        """What a later survey needs to recompute this key. They do not say in which cells the corners are."""
        return {"version": VERSION, "frame": self.frame, "cell_m": self.cell_m, "detail_m": self.detail_m, "kind": self.kind, "offsets": [list(o) for o in self.offsets],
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


def upright_outline(mesh: trimesh.Trimesh) -> Optional[np.ndarray]:
    """Outline of a solid with vertical walls and one flat floor and ceiling, or None for any other solid."""
    normal = np.abs(np.asarray(mesh.face_normals)[:, 2])
    if np.any((normal > 0.01) & (normal < 0.99)):
        return None
    shape = footprint(mesh)
    volume = abs(float(mesh.volume))
    if shape.interiors or abs(shape.area * float(mesh.extents[2]) - volume) > 0.005 * volume:
        return None                       # a courtyard, or storeys of different shape
    return np.asarray(shape.exterior.normalize().coords)[:-1]


def without_details(ring: np.ndarray, detail: float) -> np.ndarray:
    """Outline without steps and kinks smaller than `detail`. Starts at the two corners that are furthest apart, which are
    corners in every survey of the shape."""
    n = len(ring)
    a, b = divmod(int(np.argmax(np.linalg.norm(ring[:, None] - ring[None], axis=2))), n)
    ring, cut = np.roll(ring, -a, axis=0), (b - a) % n
    halves = ring[:cut + 1], np.vstack([ring[cut:], ring[:1]])
    return np.vstack([np.asarray(LineString(h).simplify(detail).coords)[:-1] for h in halves])


def best_detail(ring: np.ndarray) -> float:
    """Limit in the middle of the longest range in which the number of corners does not change."""
    counts = [len(without_details(ring, d)) for d in DETAILS_M]
    best, start = (0, 0), 0
    for k in range(1, len(counts) + 1):
        if k == len(counts) or counts[k] != counts[start]:
            best, start = max(best, (k - start, -start)), k
    length, first = best[0], -best[1]
    return float(DETAILS_M[first + length // 2])


def _centred(difference: np.ndarray, cell: float) -> np.ndarray:
    return difference - np.rint(difference / cell) * cell


def _walk(points: np.ndarray, offsets: np.ndarray, cell: float) -> Optional[np.ndarray]:
    """Points in the order of the stored corners. Both are outlines in the same direction, so only the start is unknown."""
    n = len(offsets)
    if len(points) != n:
        return None
    worst = [np.abs(_centred(np.roll(points, -k, axis=0) - offsets, cell)).max() for k in range(n)]
    return np.roll(points, -int(np.argmin(worst)), axis=0)


def _pair_up(points: np.ndarray, offsets: np.ndarray, cell: float) -> Optional[np.ndarray]:
    """Points in the order of the stored corners, when they have no natural order."""
    if len(points) != len(offsets):
        return None
    cost = np.abs(_centred(points[None, :, :] - offsets[:, None, :], cell)).max(axis=2)
    return points[linear_sum_assignment(cost)[1]]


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

    Without `stored` this is a registration: the offsets are taken from the shape itself. With `stored` (the
    `parameters()` of a registered key) the shape is corrected by the registered offsets, so that a new survey can be
    compared with the registered key.
    """
    if stored and stored.get("version") != VERSION:
        raise ValueError(f"the stored key has version {stored.get('version')}, not {VERSION}")
    frame = frame_for(geo_anchor, local_id)
    origin = np.asarray(frame.origin)
    outline = upright_outline(mesh)
    kind, detail = ("corners", 0.0) if outline is None else ("upright", 0.0)
    if outline is None:
        points = flat_faces(mesh)[0] + origin
        points = points[np.lexsort(points.T[::-1])]
    else:
        detail = float(stored["detail_m"]) if stored else best_detail(outline)
        outline = without_details(outline, detail)
        # The two heights are carried by every corner, so one row describes a wall edge: x, y, bottom, top.
        low, high = mesh.bounds[:, 2] + origin[2]
        points = np.column_stack([outline + origin[:2], np.full(len(outline), low), np.full(len(outline), high)])
    if stored:
        cell_m = float(stored["cell_m"])
        offsets = np.asarray(stored["offsets"], float)
        same_kind = stored["kind"] == kind and offsets.shape[1] == points.shape[1]
        ordered = (_walk if kind == "upright" else _pair_up)(points, offsets, cell_m) if same_kind else None
    else:
        ordered = points
        offsets = np.round(np.mod(points, cell_m), 3)
        offsets[offsets >= cell_m] = 0.0
    if ordered is None:                   # another number of corners: certainly not the registered shape as it was drawn
        ordered, cells = points, np.floor(points / cell_m).astype(np.int64)
    else:
        cells = np.rint((ordered - offsets) / cell_m).astype(np.int64)
    text = f"NK{VERSION}|{cls}|{frame.name}|{cell_m:.3f}|{detail:.2f}|{kind}|{np.round(offsets, 3).tolist()}|{cells.tolist()}"
    digest = base64.b32encode(hashlib.sha256(text.encode()).digest())[:16].decode()
    inner = compute_interior_point(mesh)
    x, y, z = np.asarray(inner) + origin + (0.0 if frame.on_map else np.array([_HALF_RANGE, _HALF_RANGE, 0.0]))
    code = morton_encode_3d(x, y, z + 1000.0, cell_size_m=LOCATOR_CELL_M)
    return NaturalKey(digest, f"M3D{code:016X}", inner, frame.name, cell_m, detail, kind, tuple(tuple(float(v) for v in o) for o in offsets))
