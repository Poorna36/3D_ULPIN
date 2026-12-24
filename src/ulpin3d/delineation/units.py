"""H3: from the rooms of a storey to property units, and from a building model to registered objects."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np
import trimesh
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union

from ulpin3d.delineation.grouping import COMMON, group_rooms
from ulpin3d.delineation.rooms import NEAR_M, RoomGraph, build_graph, room_use
from ulpin3d.delineation.scores import ALWAYS_COMMON, confidence, scores
from ulpin3d.evidence.plan_parser import LevelJSON, RoomJSON
from ulpin3d.identity.allocator import AllocationResult, ULPIN3DAllocator

NOT_A_ROOM = {"SHAFT", "DUCT", "VOID"}


@dataclass
class ProposedUnit:
    unit_id: str
    cls: str                          # U for a flat, C for a common area
    rooms: List[str]
    polygon: List[List[float]]
    mesh: trimesh.Trimesh
    z_bottom: float
    z_top: float
    floor_area_m2: float              # sum of the rooms, without walls
    volume_m3: float
    source: str                       # "plan" when the plan names the flat, otherwise the model that proposed it
    confidence: Optional[float]       # how often such a proposal is exactly right; None when the plan names the flat
    rera_unit_id: Optional[str] = None


def _graph(rooms: Sequence[RoomJSON], doors: Optional[Sequence[Any]]) -> RoomGraph:
    uses = [r.get("use") or room_use(r.get("label"), r["room_id"]) for r in rooms]
    return build_graph([Polygon(r["polygon"]) for r in rooms], uses, None if doors is None else [Polygon(d) for d in doors])


def flat_outline(rooms: Sequence[Polygon], others: Sequence[Polygon]) -> Polygon:
    """Area of a flat with the walls between its rooms, without any part of its neighbours."""
    half = NEAR_M / 2 + 0.01
    shape = unary_union([r.buffer(half, join_style="mitre") for r in rooms]).buffer(-half, join_style="mitre")
    shape = unary_union([shape, *rooms])
    near = [o for o in others if o.intersects(shape)]
    if near:
        shape = shape.difference(unary_union(near))
    shape = shape.buffer(0).simplify(0.001)
    return max(shape.geoms, key=lambda g: g.area) if isinstance(shape, MultiPolygon) else shape


class H3Delineator:

    @staticmethod
    def group(rooms: Sequence[RoomJSON], doors: Optional[Sequence[Any]] = None,
              mode: str = "normal") -> Tuple[np.ndarray, List[Optional[float]], str]:
        """Flat number of each room (COMMON for common areas), the confidence of each flat, and where this comes from.

        When the plan names the flat of every private room, the plan decides. Otherwise the learned scores and the
        optimiser make a proposal, which an examiner has to confirm.
        """
        private = [r for r in rooms if r["room_type"] != "COMMON"]
        if private and all(r.get("assigned_unit") for r in private):
            names = list(dict.fromkeys(r["assigned_unit"] for r in private))
            return np.array([COMMON if r["room_type"] == "COMMON" else names.index(r["assigned_unit"]) for r in rooms]), [None] * len(names), "plan"
        graph = _graph(rooms, doors)
        same, common, model = scores(graph, mode)
        for i, (room, use) in enumerate(zip(rooms, graph.uses)):
            # Stairs, lifts and rooms on a "common" layer are common. A corridor may also be the hall of a flat.
            if use in ALWAYS_COMMON or (room["room_type"] == "COMMON" and use != "CORRIDOR"):
                common[i] = 1.0
        label = group_rooms(graph.n, graph.pairs, same, common)
        return label, confidence(graph, label, same, model), model

    @staticmethod
    def delineate_level(level: LevelJSON, level_height: Optional[float] = None, ground_elevation: float = 0.0,
                        mode: str = "normal") -> List[ProposedUnit]:
        """Propose flats (class U) and common areas (class C) for a storey."""
        rooms = [r for r in level.get("rooms", []) if r["room_type"] not in NOT_A_ROOM]
        if not rooms:
            return []
        height = float(level["height"] if level_height is None else level_height)
        label, sure, source = H3Delineator.group(rooms, level.get("doors"), mode)
        shapes = [Polygon(r["polygon"]) for r in rooms]
        z0, number = ground_elevation + float(level["z_bottom"]), int(level.get("level_no", 1))
        members = [("U", list(np.flatnonzero(label == k)), sure[k]) for k in range(int(label.max()) + 1)] if label.max() >= 0 else []
        members += [("C", [int(i)], None) for i in np.flatnonzero(label == COMMON)]
        out, count = [], {"U": 0, "C": 0}
        for cls, inside, certainty in members:
            count[cls] += 1
            outline = flat_outline([shapes[i] for i in inside], [s for i, s in enumerate(shapes) if i not in inside])
            mesh = trimesh.creation.extrude_polygon(outline, height=height)
            mesh.apply_translation([0.0, 0.0, z0])
            out.append(ProposedUnit(
                f"L{number:02d}_{cls}{count[cls]:02d}", cls, [rooms[i]["room_id"] for i in inside], [list(p) for p in outline.exterior.coords],
                mesh, round(z0, 3), round(z0 + height, 3), round(sum(shapes[i].area for i in inside), 2), round(abs(float(mesh.volume)), 3),
                source, certainty, rooms[inside[0]].get("assigned_unit") if source == "plan" else None))
        return out

    @staticmethod
    def batch_allocate_building(allocator: ULPIN3DAllocator, parent_ulpin: str, building_structure: Any,
                                issuer_node_id: str = "MH", bld_seq: str = "B0001") -> Dict[str, AllocationResult]:
        """Register all volumes of a building model, parents before their children. Returns the results by label."""
        b = building_structure
        labels = [v.label for v in b.volumes]
        if len(set(labels)) != len(labels):
            raise ValueError("two volumes of the building have the same label")
        done: Dict[str, AllocationResult] = {}
        waiting = list(b.volumes)
        while waiting:
            ready = [v for v in waiting if v.parent_label not in labels or v.parent_label in done]
            if not ready:
                raise ValueError("the parents of these volumes form a circle")
            for v in ready:
                done[v.label] = allocator.allocate(
                    ulpin14=parent_ulpin, cls=v.cls, mesh=v.mesh, bld_seq=bld_seq, issuer_node_id=issuer_node_id,
                    parent_rid=done[v.parent_label].rid if v.parent_label in done else None,
                    data_provenance=v.data_provenance, jurisdiction=b.jurisdiction, geo_anchor=b.geo_anchor,
                    height_reference="MSL" if b.geo_anchor else "GROUND")
            waiting = [v for v in waiting if v.label not in done]
        return done
