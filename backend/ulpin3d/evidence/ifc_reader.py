"""IFC building models: spaces with their true shape, storeys and flats."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import trimesh

from ulpin3d.evidence.plan_parser import FloorPlanJSON, IFCParser, LevelJSON, make_room, room_type
from ulpin3d.evidence.provenance import LedgerStore, ProvenanceRecord
from ulpin3d.solids import footprint


@dataclass
class IfcSolid:
    """One spatial element of an IFC model with its shape in the model's own coordinates, in metres."""
    guid: str
    kind: str
    name: str
    long_name: str
    storey: Optional[str]
    unit: Optional[str]                 # name of the IfcZone (the flat) that groups the space
    mesh: Optional[trimesh.Trimesh]     # None when the model gives no shape
    properties: Dict[str, Any] = field(default_factory=dict)


def read_solids(source: Any, kinds: Tuple[str, ...] = ("IfcSpace",)) -> List[IfcSolid]:
    """Spatial elements of an IFC file or an open model."""
    import ifcopenshell
    import ifcopenshell.geom
    import ifcopenshell.util.element as element
    model = ifcopenshell.open(source) if isinstance(source, (str, os.PathLike)) else source
    settings = ifcopenshell.geom.settings()
    settings.set("use-world-coords", True)
    out = []
    for kind in kinds:
        for item in model.by_type(kind):
            mesh = None
            if item.Representation:
                shape = ifcopenshell.geom.create_shape(settings, item).geometry
                mesh = trimesh.Trimesh(np.asarray(shape.verts, float).reshape(-1, 3), np.asarray(shape.faces, int).reshape(-1, 3),
                                       process=True)
            parent = element.get_aggregate(item)
            zones = [r.RelatingGroup for r in getattr(item, "HasAssignments", ()) if r.is_a("IfcRelAssignsToGroup")
                     and r.RelatingGroup.is_a("IfcZone")]
            properties = {k: v for p in element.get_psets(item).values() for k, v in p.items() if k != "id"}
            out.append(IfcSolid(item.GlobalId, kind, item.Name or item.GlobalId, getattr(item, "LongName", None) or "",
                                parent.Name if parent is not None and parent.is_a("IfcBuildingStorey") else None,
                                zones[0].Name if zones else None, mesh, properties))
    return out


class IFCReader:
    """Reads `.ifc` and `.ifczip` files, or spaces exported as `.json`, as a floor plan with a source record."""

    def __init__(self, ledger: Optional[LedgerStore] = None) -> None:
        self.ledger = ledger

    def read(self, path: str, source_id: str, data_provenance: str, license: str = "UNKNOWN",
             notes: str = "") -> Tuple[FloorPlanJSON, ProvenanceRecord]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"IFC file not found: {path}")
        if path.lower().endswith(".json"):
            with open(path, encoding="utf-8") as fh:
                plan = IFCParser.parse_from_dict(json.load(fh), data_provenance)
        else:
            plan = self._plan(path, data_provenance)
        record = ProvenanceRecord(
            source_id=source_id, file_path=os.path.abspath(path), data_provenance=data_provenance, crs="LOCAL", datum="LOCAL",
            resolution_m=None, accuracy_sigma_m=None, license=license, download_ts=datetime.now(timezone.utc).isoformat(),
            notes=notes)
        if self.ledger:
            self.ledger.log(record)
        return plan, record

    @staticmethod
    def _plan(path: str, data_provenance: str) -> FloorPlanJSON:
        import ifcopenshell
        model = ifcopenshell.open(path)
        spaces = read_solids(model)
        if not spaces:
            raise ValueError("the model has no spaces (IfcSpace), so it says nothing about rooms or flats")
        without = [s.name for s in spaces if s.mesh is None]
        if without:
            raise ValueError(f"{len(without)} of {len(spaces)} spaces have no shape: {', '.join(without[:5])}")
        levels: List[LevelJSON] = []
        storeys: Dict[str, List[IfcSolid]] = {}
        for s in spaces:
            storeys.setdefault(s.storey or "No storey", []).append(s)
        for name, members in sorted(storeys.items(), key=lambda kv: min(m.mesh.bounds[0][2] for m in kv[1])):
            low, high = min(m.mesh.bounds[0][2] for m in members), max(m.mesh.bounds[1][2] for m in members)
            rooms = [make_room(m.name, room_type(m.name, m.long_name), [list(p) for p in footprint(m.mesh).exterior.coords], m.unit)
                     for m in members]
            levels.append({"level_no": len(levels) + 1, "level_name": name, "z_bottom": round(float(low), 3),
                           "height": round(float(high - low), 3), "rooms": rooms})
        building = next((b.Name for b in model.by_type("IfcBuilding") if b.Name), "IFC_Building")
        return {"plan_id": os.path.splitext(os.path.basename(path))[0], "version": "1.0", "source_provenance": data_provenance,
                "building_name": building, "levels": levels}
