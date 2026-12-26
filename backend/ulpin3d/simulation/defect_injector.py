"""Damage a clean model on purpose, by an exactly known amount.

Every generator returns a changed copy and a manifest that says what was done, how large it is and which rule should
notice. The size is what a check would measure on the changed model; backend/tests/unit/test_building_gen.py verifies that.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass
from enum import Enum
from typing import Callable, Dict, List, Optional, Tuple

import numpy as np
import trimesh

from ulpin3d.simulation.building_gen import BuildingStructure, GeneratedVolume


class DefectType(str, Enum):
    OVERLAP = "OVERLAP"                      # a unit reaches into its neighbour
    UNDERCOUNT = "UNDERCOUNT"                # a unit is missing, so its space belongs to nobody
    HEIGHT_ERROR = "HEIGHT_ERROR"            # the top storey rises above the building
    SPLIT_ORPHAN = "SPLIT_ORPHAN"            # a unit was divided and a strip between the parts was forgotten
    MISSING_COMMON = "MISSING_COMMON"        # a unit swallowed the corridor
    OPEN_SURFACE = "OPEN_SURFACE"            # a face is missing
    INVERTED_FACES = "INVERTED_FACES"        # all faces point inwards
    SELF_CROSSING = "SELF_CROSSING"          # the surface passes through itself
    DUPLICATE = "DUPLICATE"                  # the same unit is registered twice


@dataclass
class DefectManifest:
    defect_type: DefectType
    target_label: str
    target_class: str
    magnitude: float
    unit: str
    description: str
    expected_rule_failure: str


Result = Tuple[BuildingStructure, DefectManifest]


def move_face(mesh: trimesh.Trimesh, axis: int, upper: bool, distance: float) -> None:
    """Move the outermost face of an upright box along an axis. Positive distances make the box larger."""
    v = np.array(mesh.vertices)
    edge = v[:, axis].max() if upper else v[:, axis].min()
    v[np.abs(v[:, axis] - edge) < 1e-6, axis] += distance if upper else -distance
    mesh.vertices = v


def _update(volume: GeneratedVolume) -> None:
    volume.z_min, volume.z_max = (round(float(z), 3) for z in volume.mesh.bounds[:, 2])
    volume.volume = round(abs(float(volume.mesh.volume)), 3)


def side_by_side(volumes: List[GeneratedVolume]) -> List[Tuple[GeneratedVolume, GeneratedVolume, int]]:
    """Pairs that share a wall: (left, right, axis), where `right` starts exactly where `left` ends."""
    out = []
    for a in volumes:
        for b in volumes:
            for axis in (0, 1):
                other = 1 - axis
                (al, ah), (bl, bh) = a.mesh.bounds, b.mesh.bounds
                if abs(ah[axis] - bl[axis]) < 1e-6 and min(ah[other], bh[other]) - max(al[other], bl[other]) > 0.5 \
                        and min(ah[2], bh[2]) - max(al[2], bl[2]) > 0.5:
                    out.append((a, b, axis))
    return out


def _pick(items: List, rng: Optional[np.random.Generator], what: str):
    if not items:
        raise ValueError(f"this building has no {what}")
    return items[0 if rng is None else int(rng.integers(len(items)))]


class DefectInjector:
    """All generators take a building and an optional random generator that chooses where the defect goes."""

    @staticmethod
    def inject_overlap(building: BuildingStructure, overlap_distance_m: float = 0.50,
                       rng: Optional[np.random.Generator] = None) -> Result:
        b = copy.deepcopy(building)
        left, right, axis = _pick(side_by_side(b.get_by_class("U")), rng, "units that share a wall")
        move_face(left.mesh, axis, True, overlap_distance_m)
        _update(left)
        return b, DefectManifest(DefectType.OVERLAP, left.label, "U", overlap_distance_m, "m",
                                 f"One wall moved {overlap_distance_m} m into {right.label}.", "T2_NO_OVERLAP")

    @staticmethod
    def inject_undercount(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        b = copy.deepcopy(building)
        gone = _pick(b.get_by_class("U"), rng, "units")
        b.volumes = [v for v in b.volumes if v is not gone]
        return b, DefectManifest(DefectType.UNDERCOUNT, gone.label, "U", gone.volume, "m³", f"{gone.label} was removed.",
                                 "T2_UNASSIGNED_SPACE")

    @staticmethod
    def inject_height_error(building: BuildingStructure, excess_height_m: float = 1.20,
                            rng: Optional[np.random.Generator] = None) -> Result:
        b = copy.deepcopy(building)
        levels = b.get_by_class("L")
        if not levels:
            raise ValueError("this building has no storeys")
        top = max(levels, key=lambda v: v.mesh.bounds[1][2])
        move_face(top.mesh, 2, True, excess_height_m)
        _update(top)
        return b, DefectManifest(DefectType.HEIGHT_ERROR, top.label, "L", excess_height_m, "m",
                                 f"The top storey was raised by {excess_height_m} m.", "T2_CONTAINMENT")

    @staticmethod
    def inject_split_orphan(building: BuildingStructure, strip_m: float = 0.50,
                            rng: Optional[np.random.Generator] = None) -> Result:
        b = copy.deepcopy(building)
        whole = _pick([u for u in b.get_by_class("U") if max(u.mesh.extents[:2]) > 2 * strip_m + 1], rng, "units to divide")
        axis = int(np.argmax(whole.mesh.extents[:2]))
        length, depth = float(whole.mesh.extents[axis]), float(whole.mesh.extents[1 - axis])
        second = copy.deepcopy(whole)
        move_face(whole.mesh, axis, True, -(length + strip_m) / 2)
        move_face(second.mesh, axis, False, -(length + strip_m) / 2)
        whole.label, second.label = f"{whole.label}_A", f"{whole.label}_B"
        b.volumes.append(second)
        for part in (whole, second):
            _update(part)
        return b, DefectManifest(DefectType.SPLIT_ORPHAN, whole.label, "U", strip_m * depth * float(whole.mesh.extents[2]), "m³",
                                 f"The unit was divided, leaving a strip of {strip_m} m.", "T2_UNASSIGNED_SPACE")

    @staticmethod
    def inject_missing_common(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        """The space is still used completely, so only a comparison with the approved plan can find this."""
        b = copy.deepcopy(building)
        units, commons = b.get_by_class("U"), b.get_by_class("C")
        pairs = [p[:2] for p in side_by_side(units + commons) if {p[0].cls, p[1].cls} == {"U", "C"}]
        first, second = _pick(pairs, rng, "unit next to a common area")
        unit, common = (first, second) if first.cls == "U" else (second, first)
        size = abs(float(common.mesh.volume))
        unit.mesh = trimesh.boolean.union([unit.mesh, common.mesh], engine="manifold")
        b.volumes = [v for v in b.volumes if v is not common]
        _update(unit)
        return b, DefectManifest(DefectType.MISSING_COMMON, unit.label, "U", size, "m³", f"The unit absorbed {common.label}.",
                                 "T3_OUTLINE")

    @staticmethod
    def _change_mesh(building: BuildingStructure, rng, kind: DefectType, rule: str, text: str,
                     change: Callable[[trimesh.Trimesh], trimesh.Trimesh]) -> Result:
        b = copy.deepcopy(building)
        unit = _pick(b.get_by_class("U"), rng, "units")
        unit.mesh = change(unit.mesh)
        return b, DefectManifest(kind, unit.label, "U", 1.0, "", text, rule)

    @staticmethod
    def inject_open_surface(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        def change(m: trimesh.Trimesh) -> trimesh.Trimesh:
            return trimesh.Trimesh(m.vertices, m.faces[1:], process=False)
        return DefectInjector._change_mesh(building, rng, DefectType.OPEN_SURFACE, "T1_WATERTIGHT", "One triangle is missing.", change)

    @staticmethod
    def inject_inverted_faces(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        def change(m: trimesh.Trimesh) -> trimesh.Trimesh:
            return trimesh.Trimesh(m.vertices, m.faces[:, ::-1], process=False)
        return DefectInjector._change_mesh(building, rng, DefectType.INVERTED_FACES, "T1_ORIENTATION", "All faces point inwards.", change)

    @staticmethod
    def inject_self_crossing(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        """One corner is pushed through the opposite wall."""
        def change(m: trimesh.Trimesh) -> trimesh.Trimesh:
            v = np.array(m.vertices)
            corner = int(np.argmax(v.sum(axis=1)))
            v[corner] -= 1.4 * np.array([m.extents[0], 0.3 * m.extents[1], 0.3 * m.extents[2]])
            return trimesh.Trimesh(v, m.faces, process=False)
        return DefectInjector._change_mesh(building, rng, DefectType.SELF_CROSSING, "T1_NO_SELF_CROSSING",
                                           "One corner was pushed through the opposite wall.", change)

    @staticmethod
    def inject_duplicate(building: BuildingStructure, rng: Optional[np.random.Generator] = None) -> Result:
        b = copy.deepcopy(building)
        twin = copy.deepcopy(_pick(b.get_by_class("U"), rng, "units"))
        twin.label = f"{twin.label}_AGAIN"
        b.volumes.append(twin)
        return b, DefectManifest(DefectType.DUPLICATE, twin.label, "U", twin.volume, "m³", "The same unit appears twice.",
                                 "T2_NO_OVERLAP")


GENERATORS: Dict[DefectType, Callable[..., Result]] = {t: getattr(DefectInjector, f"inject_{t.value.lower()}") for t in DefectType}
