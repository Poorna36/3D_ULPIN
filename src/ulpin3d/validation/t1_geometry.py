"""T1: is the shape a proper solid?"""
from __future__ import annotations

from typing import List

import trimesh

from ulpin3d.solids import crossing_faces
from ulpin3d.validation.explain import ExplainObject, create_finding


class T1GeometryValidator:

    @staticmethod
    def validate(rid: str, mesh: trimesh.Trimesh, data_provenance: str = "SYNTHETIC") -> List[ExplainObject]:
        """Closed, positive volume, one piece, faces outwards, no face passing through another."""
        def finding(predicate: str, status: str, text: str, magnitude: float = 0.0, unit: str = "") -> ExplainObject:
            return create_finding("T1", predicate, status, rid, magnitude=magnitude, unit=unit, recommendation=text,
                                  data_provenance=data_provenance)

        if not isinstance(mesh, trimesh.Trimesh) or len(mesh.faces) == 0:
            return [finding("T1_VALID_MESH", "FAIL", "There is no surface to check.")]
        # A shape is judged by its corners, so corners stored twice are joined first.
        mesh = trimesh.Trimesh(mesh.vertices, mesh.faces, process=True)
        closed = mesh.is_watertight and mesh.is_winding_consistent
        found = [finding("T1_WATERTIGHT", "PASS" if closed else "FAIL",
                         "The surface is closed." if closed else "The surface has holes or loose edges.")]
        if not closed:
            text = "Cannot be checked while the surface is open."
            return found + [finding(p, "UNVERIFIABLE", text) for p in
                            ("T1_POSITIVE_VOLUME", "T1_ORIENTATION", "T1_SINGLE_BODY", "T1_NO_SELF_CROSSING")]
        volume = float(mesh.volume)
        found.append(finding("T1_POSITIVE_VOLUME", "PASS" if abs(volume) > 1e-6 else "FAIL",
                             f"Volume {abs(volume):.3f} m³." if abs(volume) > 1e-6 else "The shape encloses no volume.",
                             abs(volume), "m³"))
        found.append(finding("T1_ORIENTATION", "PASS" if volume > 0 else "FAIL",
                             "All faces point outwards." if volume > 0 else "The faces point inwards."))
        bodies = mesh.body_count
        found.append(finding("T1_SINGLE_BODY", "PASS" if bodies == 1 else "WARN",
                             "The shape is one piece." if bodies == 1 else f"The shape has {bodies} separate surfaces: "
                             "either loose parts or a closed hollow. An examiner should look at it.", bodies))
        crossings = crossing_faces(mesh)
        found.append(finding("T1_NO_SELF_CROSSING", "PASS" if crossings == 0 else "FAIL",
                             "No face passes through another." if crossings == 0
                             else f"{crossings} pairs of triangles pass through each other.", crossings))
        return found
