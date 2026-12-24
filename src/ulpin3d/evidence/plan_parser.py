"""Floor plans from DXF drawings and JSON files.

The parsers copy what the file says. A file without units, or a room without a shape, is refused: guessing a size
would end up as an area in a property record.
"""
from __future__ import annotations

import os
from typing import Any, Dict, List, Optional, TypedDict

import ezdxf
from shapely.geometry import Polygon

METRES = {1: 0.0254, 2: 0.3048, 4: 0.001, 5: 0.01, 6: 1.0, 14: 0.1}   # DXF $INSUNITS codes


class RoomJSON(TypedDict):
    room_id: str
    room_type: str                  # UNIT, COMMON, SHAFT, PARKING or BASEMENT
    polygon: List[List[float]]      # closed ring in metres
    area_sqm: float
    assigned_unit: Optional[str]    # flat the room belongs to, when the plan says so


class LevelJSON(TypedDict):
    level_no: int
    level_name: str
    z_bottom: float
    height: float
    rooms: List[RoomJSON]


class FloorPlanJSON(TypedDict):
    plan_id: str
    version: str
    source_provenance: str
    building_name: str
    levels: List[LevelJSON]


KEYWORDS = (("SHAFT", ("SHAFT", "DUCT", "VOID", "RISER")),
            ("COMMON", ("CORRIDOR", "STAIR", "COMMON", "LOBBY", "FOYER", "LIFT", "PASSAGE")),
            ("PARKING", ("PARKING", "SLOT", "GARAGE", "CARPARK")),
            ("BASEMENT", ("BASEMENT", "CELLAR")))


def room_type(*names: Optional[str]) -> str:
    """Type of a room from its layer or its names. Anything not recognised counts as part of a flat."""
    text = " ".join(n for n in names if n).upper()
    return next((kind for kind, words in KEYWORDS if any(w in text for w in words)), "UNIT")


def make_room(room_id: str, kind: str, points: List[List[float]], unit: Optional[str]) -> RoomJSON:
    if len(points) < 3:
        raise ValueError(f"room {room_id} has no shape")
    ring = [[float(x), float(y)] for x, y in points]
    if ring[0] != ring[-1]:
        ring.append(ring[0])
    shape = Polygon(ring)
    if not shape.is_valid or shape.area <= 0:
        raise ValueError(f"the outline of room {room_id} crosses itself or has no area")
    return {"room_id": room_id, "room_type": kind, "polygon": ring, "area_sqm": round(shape.area, 2), "assigned_unit": unit}


class DXFParser:
    """Closed polylines of a DXF drawing, one room each. The layer name gives the type (AutoDCR style)."""

    @staticmethod
    def parse(path: str, z_bottom: float = 0.0, floor_height: float = 3.0, data_provenance: str = "UNVERIFIED",
              metres_per_unit: Optional[float] = None) -> FloorPlanJSON:
        """`metres_per_unit` is needed only when the drawing does not state its units."""
        doc = ezdxf.readfile(path)
        scale = metres_per_unit or METRES.get(doc.header.get("$INSUNITS", 0))
        if not scale:
            raise ValueError("the drawing does not say which units it uses; pass metres_per_unit")
        rooms: List[RoomJSON] = []
        for entity in doc.modelspace():
            if entity.dxftype() == "LWPOLYLINE":
                points = [[p[0] * scale, p[1] * scale] for p in entity.get_points()]
            elif entity.dxftype() == "POLYLINE":
                points = [[v.dxf.location.x * scale, v.dxf.location.y * scale] for v in entity.vertices]
            else:
                continue
            if len(points) < 3:
                continue
            kind, number = room_type(entity.dxf.layer), len(rooms) + 1
            rooms.append(make_room(f"RM-{number:03d}", kind, points, f"U-{number:02d}" if kind == "UNIT" else None))
        name = os.path.splitext(os.path.basename(path))[0]
        return {"plan_id": name, "version": "1.0", "source_provenance": data_provenance, "building_name": name,
                "levels": [{"level_no": 1, "level_name": "Typical_Floor_01", "z_bottom": z_bottom, "height": floor_height,
                            "rooms": rooms}]}

    @staticmethod
    def create_synthetic_dxf(path: str, units: List[Dict[str, Any]], commons: Optional[List[Dict[str, Any]]] = None,
                             shafts: Optional[List[Dict[str, Any]]] = None) -> None:
        """Write a small drawing in metres, for tests."""
        doc = ezdxf.new(dxfversion="R2010")
        doc.header["$INSUNITS"] = 6
        space = doc.modelspace()
        for layer, colour, shapes in (("UNIT", 1, units), ("COMMON", 3, commons), ("SHAFT", 7, shafts)):
            doc.layers.add(layer, color=colour)
            for shape in shapes or []:
                space.add_lwpolyline(shape["points"], close=True, dxfattribs={"layer": layer})
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        doc.saveas(path)


class IFCParser:
    """Building spaces exported from a BIM tool as JSON. Real IFC files are read by `ifc_reader.py`."""

    @staticmethod
    def parse_from_dict(data: Dict[str, Any], data_provenance: str = "UNVERIFIED") -> FloorPlanJSON:
        """Each space needs `Polygon`, `Elevation` and `Height`. Raises ValueError when one is missing."""
        name = data.get("Name", "IFC_Building")
        floors: Dict[float, List[Dict[str, Any]]] = {}
        for i, space in enumerate(data.get("Site", {}).get("Building", {}).get("Spaces", []), 1):
            missing = [k for k in ("Polygon", "Elevation", "Height") if space.get(k) is None]
            if missing:
                raise ValueError(f"space {space.get('Name', i)} has no {', '.join(missing)}")
            floors.setdefault(round(float(space["Elevation"]), 3), []).append(space)
        levels: List[LevelJSON] = []
        for number, z in enumerate(sorted(floors), 1):
            rooms = []
            for space in floors[z]:
                kind = room_type(space.get("Description"), space.get("Name"))
                rooms.append(make_room(space.get("Name") or f"SPACE-{len(rooms) + 1:02d}", kind, space["Polygon"],
                                       space.get("Unit")))
            levels.append({"level_no": number, "level_name": f"Level_{number:02d}", "z_bottom": z,
                           "height": max(float(s["Height"]) for s in floors[z]), "rooms": rooms})
        return {"plan_id": name, "version": "1.0", "source_provenance": data_provenance, "building_name": name, "levels": levels}
