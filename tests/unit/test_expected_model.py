"""
Unit Tests for Expected-Model Pipeline (Phase 5)
Conforms to docs/methods/pipeline.md § 4.2 and Phase 5.8.
"""
import os
import tempfile
from ulpin3d.evidence.plan_parser import DXFParser
from ulpin3d.evidence.plan_to_levels import PlanToLevels


def test_dxf_parsing_and_3d_extrusion():
    tmp_base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".tmp"))
    os.makedirs(tmp_base, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=tmp_base) as tmpdir:
        dxf_path = os.path.join(tmpdir, "test_floor_plan.dxf")

        # 1. Create a synthetic AutoDCR DXF with 2 units, 1 corridor, and 1 shaft
        units = [
            {"points": [(0, 0), (10, 0), (10, 8), (0, 8)]},
            {"points": [(12, 0), (22, 0), (22, 8), (12, 8)]}
        ]
        commons = [
            {"points": [(10, 0), (12, 0), (12, 8), (10, 8)]}  # Corridor between units
        ]
        shafts = [
            {"points": [(0, 8), (2, 8), (2, 10), (0, 10)]}     # Ventilation shaft
        ]
        DXFParser.create_synthetic_dxf(dxf_path, units, commons, shafts)

        # 2. Parse DXF to FloorPlanJSON
        floor_plan = DXFParser.parse(dxf_path, z_bottom=0.0, floor_height=3.2)
        assert floor_plan["version"] == "1.0"
        assert len(floor_plan["levels"]) == 1

        rooms = floor_plan["levels"][0]["rooms"]
        assert len(rooms) == 4
        room_types = [r["room_type"] for r in rooms]
        assert "UNIT" in room_types
        assert "COMMON" in room_types
        assert "SHAFT" in room_types

        # 3. Extrude to 3D Legal Space
        bld = PlanToLevels.extrude_floor_plan(floor_plan, ground_elevation=5.0)
        assert bld.floor_count == 1
        assert bld.height == 3.2

        # Verify classes generated: U (units), C (corridor), L (level hull), B (building hull)
        # Shafts MUST be omitted from volumetric legal space
        vol_classes = {v.cls for v in bld.volumes}
        assert "U" in vol_classes
        assert "C" in vol_classes
        assert "L" in vol_classes
        assert "B" in vol_classes

        # Verify all meshes are watertight and have positive volume
        for v in bld.volumes:
            assert v.mesh.is_watertight, f"Volume {v.label} class {v.cls} is not watertight!"
            assert v.volume > 0.0, f"Volume {v.label} volume <= 0"
