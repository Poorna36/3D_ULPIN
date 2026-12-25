"""T2: do the volumes fit together?

Distances are compared, not volumes: "this flat reaches 6 cm into the next one" can be weighed against a survey error,
"1.4 m³" cannot. All verdicts come from `decision.py`.
"""
from __future__ import annotations

from typing import List, Optional, Sequence, Tuple

import trimesh

from ulpin3d.evidence.sigma_propagation import EXACT, PositionError
from ulpin3d.solids import SolidError, gap, outside_volume, overlap, union_volume
from ulpin3d.validation.decision import P_FAIL, Decision, cannot_decide, decide
from ulpin3d.validation.explain import ExplainObject, create_finding, from_decision
from ulpin3d.validation.policy import limit

# Classes that may not share space with each other. Utilities may cross other objects under an easement.
CONFLICTS = {"S": "S", "B": "BETA", "L": "LETA", "U": "UCPETA", "C": "UCPETA", "P": "UCPETA", "E": "EBLUCPTA",
             "T": "TBLUCPEA", "A": "ABLUCPET", "I": "I"}


def _verdict(depth: float, tolerance: float, a: PositionError, b: PositionError, vertical: bool, p_fail: float = P_FAIL) -> Decision:
    """Verdict on how far one shape reaches where it should not. A shared wall of one survey is a single wall."""
    rounding = limit("file_rounding_m")
    same_wall = bool(a.source) and a.source == b.source and abs(depth) <= rounding
    if same_wall or (a.exact and b.exact):
        return decide(max(depth, 0.0), max(tolerance, rounding), 0.0)
    return decide(depth, tolerance, a.between(b, vertical), p_fail=p_fail)


class T2TopologyValidator:

    @staticmethod
    def check_no_overlap(mesh_a: trimesh.Trimesh, mesh_b: trimesh.Trimesh, rid_a: str, rid_b: str,
                         error_a: PositionError = EXACT, error_b: PositionError = EXACT,
                         tolerance_m: Optional[float] = None, data_provenance: str = "SYNTHETIC",
                         neighbours: int = 1) -> ExplainObject:
        """Two volumes may not share space (beyond `tolerance_m`, measured across the overlap).

        `neighbours` is how many volumes the first one is compared with. Each comparison gets its share of the 5% for false
        alarms, so an object with many neighbours is not accused more often.
        """
        tolerance = limit("overlap_m") if tolerance_m is None else tolerance_m
        try:
            o = overlap(mesh_a, mesh_b)
            if o.volume == 0:
                o = gap(mesh_a, mesh_b)
        except SolidError as e:
            return from_decision("T2", "T2_NO_OVERLAP", cannot_decide(f"Not comparable: {e}."), rid_a, rid_b,
                                 data_provenance=data_provenance)
        text = (f"The volumes share {o.volume:.3f} m³ and overlap by {o.thickness:.3f} m." if o.volume
                else f"The volumes are {-o.thickness:.3f} m apart.")
        return from_decision("T2", "T2_NO_OVERLAP", _verdict(o.thickness, tolerance, error_a, error_b, o.vertical, P_FAIL / max(neighbours, 1)),
                             rid_a, rid_b, text, unit="m", data_provenance=data_provenance)

    @staticmethod
    def check_containment(child_mesh: trimesh.Trimesh, parent_mesh: trimesh.Trimesh, child_rid: str, parent_rid: str,
                          child_error: PositionError = EXACT, parent_error: PositionError = EXACT,
                          tolerance_m: Optional[float] = None, data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """A child must lie inside its parent."""
        tolerance = limit("overlap_m") if tolerance_m is None else tolerance_m
        try:
            o = outside_volume(child_mesh, parent_mesh)
        except SolidError as e:
            return from_decision("T2", "T2_CONTAINMENT", cannot_decide(f"Not comparable: {e}."), child_rid, parent_rid,
                                 data_provenance=data_provenance)
        text = (f"{o.volume:.3f} m³ lie outside the parent, reaching {o.thickness:.3f} m out of it." if o.volume
                else "Nothing lies outside the parent.")
        return from_decision("T2", "T2_CONTAINMENT", _verdict(o.thickness, tolerance, child_error, parent_error, o.vertical),
                             child_rid, parent_rid, text, unit="m", data_provenance=data_provenance)

    @staticmethod
    def check_unassigned_space(parent_mesh: trimesh.Trimesh, child_meshes: Sequence[trimesh.Trimesh], parent_rid: str,
                               walls_are_shared: bool = True, tolerance_m3: float = 0.05,
                               data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """Space of a parent that no child covers.

        This only makes sense when units meet in the middle of their walls. With inner-face boundaries the wall volume
        is always left over, and then the check cannot tell a wall from a forgotten room.
        """
        try:
            left = abs(float(parent_mesh.volume)) - (union_volume(list(child_meshes)) if child_meshes else 0.0)
        except SolidError as e:
            return from_decision("T2", "T2_UNASSIGNED_SPACE", cannot_decide(f"Not comparable: {e}."), parent_rid,
                                 data_provenance=data_provenance)
        if not walls_are_shared:
            status, text = "UNVERIFIABLE", f"{left:.2f} m³ belong to no unit. Walls are not registered, so this may be normal."
        elif abs(left) <= tolerance_m3:
            status, text = "PASS", "Every part of the parent belongs to a unit or a common area."
        else:
            status = "FAIL"
            text = f"{left:.2f} m³ of the parent belong to nobody." if left > 0 else f"The children are {-left:.2f} m³ too large."
        return create_finding("T2", "T2_UNASSIGNED_SPACE", status, parent_rid, magnitude=left, unit="m³",
                              limit=tolerance_m3, recommendation=text, data_provenance=data_provenance)

    @staticmethod
    def check_vertical_order(levels: List[Tuple[str, float, float]], sigma_z: Optional[float] = 0.0,
                             tolerance_m: Optional[float] = None, data_provenance: str = "SYNTHETIC") -> List[ExplainObject]:
        """Each storey must start above the one below, and not before that one ends."""
        tolerance = max(limit("overlap_m") if tolerance_m is None else tolerance_m, 0.0 if sigma_z else limit("file_rounding_m"))
        step = None if sigma_z is None else sigma_z * 2 ** 0.5
        found = []
        for (rid, floor, ceiling), (above, next_floor, _) in zip(levels, levels[1:]):
            if floor >= next_floor:
                verdict, text = decide(floor - next_floor, 0.0, step), "The storeys are in the wrong order."
                if verdict.status == "PASS":     # equal heights are not an order either
                    verdict = decide(1.0, 0.0, 0.0)
            else:
                verdict = decide(ceiling - next_floor, tolerance, step)
                text = f"The storey ends {next_floor - ceiling:.3f} m below the next one."
            found.append(from_decision("T2", "T2_VERTICAL_ORDER", verdict, rid, above, text, unit="m",
                                       data_provenance=data_provenance))
        return found
