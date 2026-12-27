"""
Floor plan to 3D: every room becomes a solid, every storey and the building the space their rooms cover.
"""
from typing import List
import trimesh
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union

from ulpin3d.evidence.plan_parser import FloorPlanJSON
from ulpin3d.simulation.building_gen import GeneratedVolume, BuildingStructure


ROOM_TYPE_TO_CLASS = {
    "UNIT": "U",
    "RESIDENTIAL": "U",
    "COMMERCIAL": "U",
    "COMMON": "C",
    "CORRIDOR": "C",
    "STAIRS": "C",
    "LOBBY": "C",
    "PARKING": "P",
    "BASEMENT": "T",
}


WALL_GAP_M = 0.30      # rooms closer than this are separated by a wall, not by open space


def covered_area(shapes: List[Polygon]) -> Polygon:
    """Area covered by rooms and the walls between them. Courtyards and corners outside the building stay out."""
    half = WALL_GAP_M / 2
    joined = unary_union([s.buffer(half, join_style="mitre") for s in shapes]).buffer(-half, join_style="mitre").simplify(0.001)
    if isinstance(joined, MultiPolygon):
        raise ValueError(f"the rooms of this storey form {len(joined.geoms)} separate parts")
    return joined


class PlanToLevels:
    """
    Extrudes 2D architectural floor plan polygons into watertight 3D polyhedral
    cadastral solids with proper classification and parent-child containment.
    """

    @staticmethod
    def extrude_floor_plan(
        plan: FloorPlanJSON,
        ground_elevation: float = 0.0
    ) -> BuildingStructure:
        volumes: List[GeneratedVolume] = []
        bld_name = plan.get("building_name", "Building")
        levels = plan.get("levels", [])

        floors: List[trimesh.Trimesh] = []
        total_z_min = float("inf")
        total_z_max = float("-inf")

        for lvl in levels:
            lvl_no = lvl["level_no"]
            lvl_name = lvl.get("level_name", f"Level_{lvl_no:02d}")
            z_bot = ground_elevation + float(lvl["z_bottom"])
            h = float(lvl["height"])
            z_top = z_bot + h

            total_z_min = min(total_z_min, z_bot)
            total_z_max = max(total_z_max, z_top)

            shapes: List[Polygon] = []

            for r in lvl.get("rooms", []):
                rtype = r["room_type"].upper()
                # Special handling: Shafts, voids, and ducts are voids (no solid, no RID)
                poly2d = Polygon(r["polygon"])
                shapes.append(poly2d)
                if rtype in {"SHAFT", "DUCT", "VOID"}:
                    continue
                cls = ROOM_TYPE_TO_CLASS.get(rtype, "U")

                # Extrude 2D polygon to watertight 3D solid
                mesh = trimesh.creation.extrude_polygon(poly2d, height=h)
                mesh.apply_translation([0.0, 0.0, z_bot])
                mesh.fix_normals()

                vol = abs(float(mesh.volume))
                gv = GeneratedVolume(
                    cls=cls,
                    label=f"{bld_name}_{lvl_name}_{r['room_id']}",
                    mesh=mesh,
                    z_min=round(z_bot, 3),
                    z_max=round(z_top, 3),
                    volume=round(vol, 3),
                    parent_label=f"{bld_name}_{lvl_name}",
                    data_provenance=plan.get("source_provenance", "SYNTHETIC")
                )
                volumes.append(gv)

            # Create Level envelope volume (Class L)
            if shapes:
                lvl_hull = trimesh.creation.extrude_polygon(covered_area(shapes), height=h)
                lvl_hull.apply_translation([0.0, 0.0, z_bot])
                floors.append(lvl_hull)
                lvl_vol = GeneratedVolume(
                    cls="L",
                    label=f"{bld_name}_{lvl_name}",
                    mesh=lvl_hull,
                    z_min=round(z_bot, 3),
                    z_max=round(z_top, 3),
                    volume=round(abs(float(lvl_hull.volume)), 3),
                    parent_label=f"{bld_name}_Envelope",
                    data_provenance=plan.get("source_provenance", "SYNTHETIC")
                )
                volumes.append(lvl_vol)

        # Create Building envelope volume (Class B)
        if floors:
            bld_hull = floors[0] if len(floors) == 1 else trimesh.boolean.union(floors, engine="manifold")
            bld_vol = GeneratedVolume(
                cls="B",
                label=f"{bld_name}_Envelope",
                mesh=bld_hull,
                z_min=round(total_z_min, 3),
                z_max=round(total_z_max, 3),
                volume=round(abs(float(bld_hull.volume)), 3),
                parent_label=None,
                data_provenance=plan.get("source_provenance", "SYNTHETIC")
            )
            volumes.append(bld_vol)

        return BuildingStructure(
            name=bld_name,
            zone="ZONE-1",
            ground_elevation=ground_elevation,
            height=round(total_z_max - total_z_min, 3) if total_z_max > total_z_min else 0.0,
            floor_count=len(levels),
            volumes=volumes
        )
