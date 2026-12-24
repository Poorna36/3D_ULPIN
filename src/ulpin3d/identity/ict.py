"""Identity continuity test: is a new geometry still the same object?

The answer decides whether an object keeps its permanent ID. Only shape, place, class and parent are used.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, List, Optional

import numpy as np
import trimesh

from ulpin3d.solids import SolidError, overlap

SAME = 0.90         # shared part of the volume from which two shapes count as the same (E2 tests this choice)
PART = 0.60         # below this share, a shape is only a part of the other one
APART = 0.05        # below this overlap the shapes have nothing to do with each other


class ICTDecision(str, Enum):
    CONTINUE = "CONTINUE"      # same object: keeps its ID and gets a new version
    AMBIGUOUS = "AMBIGUOUS"    # an examiner has to decide
    SPLIT = "SPLIT"            # the new shape is a part of the old object
    MERGE = "MERGE"            # the new shape swallows old objects
    NEW = "NEW"                # a new object


@dataclass
class ICTResult:
    decision: ICTDecision
    iou_3d: Optional[float]           # shared volume / joint volume; None when it cannot be computed
    centroid_shift: Optional[float]   # metres
    class_match: bool
    parent_match: bool
    details: Dict[str, Any]

    @property
    def score(self) -> float:
        return self.iou_3d or 0.0


def compute_mesh_intersection_volume(mesh_a: trimesh.Trimesh, mesh_b: trimesh.Trimesh) -> float:
    """Common volume of two closed solids. Raises SolidError for open shapes instead of guessing."""
    return overlap(mesh_a, mesh_b).volume


def compute_iou_3d(mesh_a: trimesh.Trimesh, mesh_b: trimesh.Trimesh) -> float:
    shared = overlap(mesh_a, mesh_b).volume
    return float(np.clip(shared / (abs(mesh_a.volume) + abs(mesh_b.volume) - shared), 0.0, 1.0))


def ict_evaluate(old_mesh: Optional[trimesh.Trimesh], new_mesh: trimesh.Trimesh, old_cls: Optional[str] = None,
                 new_cls: str = "U", old_parent_rid: Optional[str] = None, new_parent_rid: Optional[str] = None,
                 overlapping_old_meshes: Optional[List[trimesh.Trimesh]] = None,
                 tau_hi: float = SAME, tau_lo: float = PART) -> ICTResult:
    """Compare a new geometry with the registered one.

    With `v_old` and `v_new` the shares of each shape that lie inside the other:
    CONTINUE when the shapes, class and parent agree; SPLIT when the new shape is a part of the old one;
    MERGE when it swallows the old one or more; NEW when they hardly touch; otherwise AMBIGUOUS.
    """
    class_match = old_cls is None or old_cls == new_cls
    parent_match = old_parent_rid is None or new_parent_rid is None or old_parent_rid == new_parent_rid

    def result(decision: ICTDecision, reason: str, iou: Optional[float] = None, shift: Optional[float] = None,
               **extra: Any) -> ICTResult:
        return ICTResult(decision, None if iou is None else round(iou, 4), None if shift is None else round(shift, 4),
                         class_match, parent_match, {"reason": reason, **extra})

    if old_mesh is None:
        return result(ICTDecision.NEW, "No earlier geometry was given.")
    try:
        if overlapping_old_meshes and len(overlapping_old_meshes) > 1:
            swallowed = sum(overlap(m, new_mesh).volume >= tau_hi * abs(m.volume) for m in overlapping_old_meshes)
            if swallowed > 1:
                return result(ICTDecision.MERGE, f"The new shape contains {swallowed} registered objects.",
                              overlapping_count=swallowed)
        shared = overlap(old_mesh, new_mesh).volume
    except SolidError as e:
        return result(ICTDecision.AMBIGUOUS, f"The shapes cannot be compared: {e}.")

    old_volume, new_volume = abs(old_mesh.volume), abs(new_mesh.volume)
    iou, v_old, v_new = shared / (old_volume + new_volume - shared), shared / old_volume, shared / new_volume
    shift = float(np.linalg.norm(old_mesh.center_mass - new_mesh.center_mass))
    shares = {"share_of_old": round(v_old, 4), "share_of_new": round(v_new, 4), "tau_hi": tau_hi, "tau_lo": tau_lo}
    if iou < APART:
        return result(ICTDecision.NEW, "The shapes hardly overlap.", iou, shift, **shares)
    if iou >= tau_hi:
        if class_match and parent_match:
            return result(ICTDecision.CONTINUE, "Same shape, class and parent.", iou, shift, **shares)
        return result(ICTDecision.AMBIGUOUS, "Same shape, but the class or parent differs.", iou, shift, **shares)
    if v_new >= tau_hi and v_old <= tau_lo:
        return result(ICTDecision.SPLIT, "The new shape is a part of the registered object.", iou, shift, **shares)
    if v_old >= tau_hi and v_new <= tau_lo:
        return result(ICTDecision.MERGE, "The registered object is a part of the new shape.", iou, shift, **shares)
    return result(ICTDecision.AMBIGUOUS, "The shapes overlap, but not enough to decide.", iou, shift, **shares)
