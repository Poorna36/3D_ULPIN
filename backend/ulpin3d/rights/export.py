"""Exports of a building with real geometry: CityJSON 2.0, IFC 4.3 and LADM classes as JSON.

All three carry the same IDs and shapes. Reading a file back and recomputing the natural key gives the registered key
(backend/tests/integration/test_roundtrip.py), so an ID can be checked in another program without access to the registry.
"""
from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Sequence, Tuple

import trimesh

from ulpin3d.identity.placement import frame_for, mesh_of
from ulpin3d.identity.registry import RegistryStore
from ulpin3d.rights.cityjson import CityJSONWriter
from ulpin3d.rights.rrr_model import Right
from ulpin3d.simulation.building_gen import BuildingStructure

NOTE = "Prototype ID of a research project. Not an official ULPIN."
CITYJSON_TYPE = {"B": "Building", "L": "BuildingStorey", "U": "BuildingUnit", "C": "BuildingUnit", "P": "BuildingUnit"}
# A building, its storeys and its units fill the same space three times. They are three levels of detail of one thing.
LEVEL_OF_DETAIL = {"B": "1", "L": "2", "U": "3", "C": "3", "P": "3"}
CLASS_NAME = {"S": "Land parcel column", "B": "Building", "L": "Storey", "U": "Unit", "C": "Common area", "P": "Parking",
              "A": "Airspace lot", "T": "Tunnel or underground lot", "E": "Elevated corridor", "I": "Utility segment"}


@dataclass
class ExportObject:
    rid: str
    cls: str
    mesh: trimesh.Trimesh                  # x and y relative to the building's anchor, z absolute
    parent: Optional[str] = None
    attributes: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ExportBuilding:
    name: str
    objects: List[ExportObject]
    anchor: Optional[Tuple[float, float, float]] = None      # longitude, latitude, ground height
    height_reference: str = "UNKNOWN"

    @classmethod
    def from_structure(cls, b: BuildingStructure) -> "ExportBuilding":
        labels = {v.label for v in b.volumes}
        return cls(b.name, [ExportObject(v.label, v.cls, v.mesh, v.parent_label if v.parent_label in labels else None,
                                         {"dataProvenance": v.data_provenance}) for v in b.volumes], b.geo_anchor)

    @classmethod
    def from_registry(cls, store: RegistryStore, ulpin14: str, bld_seq: str) -> "ExportBuilding":
        """All registered objects of a building. Raises LookupError when there are none or they have different anchors."""
        records = [store.resolve_rid(rid, include_geometry=True) for c in CLASS_NAME
                   for rid in store.building_objects(ulpin14, bld_seq, c)]
        records = [r for r in records if r and r.get("geometry")]
        if not records:
            raise LookupError(f"nothing is registered for building {ulpin14}-{bld_seq}")
        anchors = {tuple(r["geometry"].get("origin") or ()) for r in records}
        if len(anchors) != 1:
            raise LookupError("the objects of this building have different map anchors")
        rids = {r["rid"] for r in records}
        objects = [ExportObject(r["rid"], r["cls"], mesh_of(r["geometry"]), r["parent_rid"] if r["parent_rid"] in rids else None, {
            "naturalKey": r["current_nk"]["digest"], "keyParameters": r["nk_parameters"], "dataProvenance": r["data_provenance"],
            "legalBasis": r["legal_basis_status"]}) for r in records]
        return cls(f"{ulpin14}-{bld_seq}", objects, next(iter(anchors)) or None, records[0]["geometry"].get("height_reference", "UNKNOWN"))

    @property
    def epsg(self) -> Optional[int]:
        return int(frame_for(self.anchor).name[5:]) if self.anchor else None

    @property
    def offset(self) -> Tuple[float, float, float]:
        return frame_for(self.anchor).origin

    def of_class(self, *classes: str) -> List[ExportObject]:
        return [o for o in self.objects if o.cls in classes]


# ---------------------------------------------------------------- CityJSON
def to_cityjson(b: ExportBuilding) -> Dict[str, Any]:
    """CityJSON 2.0. Volumes that CityJSON has no solid type for (parcel column, tunnel, air) become generic objects."""
    w = CityJSONWriter(epsg=b.epsg, title=b.name)
    order = {c: i for i, c in enumerate("SBLUCPTEAI")}
    written = set()
    for o in sorted(b.objects, key=lambda o: order[o.cls]):
        kind = CITYJSON_TYPE.get(o.cls, "GenericCityObject")
        parent = o.parent if o.parent in written and o.cls in "LUCP" else None
        if kind in ("BuildingStorey", "BuildingUnit") and parent is None:
            kind = "GenericCityObject"         # CityJSON allows storeys and units only inside a building
        w.add(o.rid, kind, {"ulpinClass": o.cls, "volume_m3": round(abs(float(o.mesh.volume)), 3), "note": NOTE,
                            "heightReference": b.height_reference, **o.attributes},
              w.triangles(o.mesh.vertices + b.offset, o.mesh.faces, LEVEL_OF_DETAIL.get(o.cls, "1")), parent)
        written.add(o.rid)
    return w.document()


# ---------------------------------------------------------------- IFC
def to_ifc(b: ExportBuilding) -> Any:
    """IFC 4.3 model: project, site, building, storeys, and spaces for units, common areas and parking.

    Volumes outside a building (tunnel, air, corridor) are spatial zones. The map position is stored as a coordinate
    operation, so coordinates in the file stay small.
    """
    import ifcopenshell
    import ifcopenshell.api
    import ifcopenshell.guid

    f = ifcopenshell.file(schema="IFC4X3")

    def make(kind: str, rid: str, **attributes: Any) -> Any:
        guid = ifcopenshell.guid.compress(uuid.uuid5(uuid.NAMESPACE_URL, f"ulpin3d:{kind}:{rid}").hex)
        return f.create_entity(kind, GlobalId=guid, Name=rid, **attributes)

    project = make("IfcProject", b.name)
    ifcopenshell.api.run("unit.assign_unit", f, length={"is_metric": True, "raw": "METERS"}, area={"is_metric": True, "raw": "METERS"},
                         volume={"is_metric": True, "raw": "METERS"})
    model = ifcopenshell.api.run("context.add_context", f, context_type="Model")
    body = ifcopenshell.api.run("context.add_context", f, context_type="Model", context_identifier="Body", target_view="MODEL_VIEW",
                                parent=model)
    if b.epsg:
        crs = f.create_entity("IfcProjectedCRS", Name=f"EPSG:{b.epsg}")
        f.create_entity("IfcMapConversion", SourceCRS=model, TargetCRS=crs, Eastings=b.offset[0], Northings=b.offset[1],
                        OrthogonalHeight=0.0)

    def fill(item: Any, o: ExportObject) -> Any:
        points = f.create_entity("IfcCartesianPointList3D", CoordList=[[float(c) for c in v] for v in o.mesh.vertices])
        faces = f.create_entity("IfcTriangulatedFaceSet", Coordinates=points, Closed=True,
                                CoordIndex=[[int(i) + 1 for i in t] for t in o.mesh.faces])
        shape = f.create_entity("IfcShapeRepresentation", ContextOfItems=body, RepresentationIdentifier="Body",
                                RepresentationType="Tessellation", Items=[faces])
        item.Representation = f.create_entity("IfcProductDefinitionShape", Representations=[shape])
        ifcopenshell.api.run("geometry.edit_object_placement", f, product=item)
        pset = ifcopenshell.api.run("pset.add_pset", f, product=item, name="Ulpin3D_LegalSpace")
        ifcopenshell.api.run("pset.edit_pset", f, pset=pset, properties={
            "RID": o.rid, "Class": o.cls, "HeightReference": b.height_reference, "Note": NOTE,
            **{k: str(v) for k, v in o.attributes.items()}})
        return item

    parcel, shell = b.of_class("S"), b.of_class("B")
    site = make("IfcSite", parcel[0].rid if parcel else f"{b.name} site")
    building = make("IfcBuilding", shell[0].rid if shell else b.name)
    if parcel:
        fill(site, parcel[0])
    if shell:
        fill(building, shell[0])
    ifcopenshell.api.run("aggregate.assign_object", f, products=[site], relating_object=project)
    ifcopenshell.api.run("aggregate.assign_object", f, products=[building], relating_object=site)
    storeys = {o.rid: fill(make("IfcBuildingStorey", o.rid, Elevation=float(o.mesh.bounds[0][2])), o) for o in b.of_class("L")}
    if storeys:
        ifcopenshell.api.run("aggregate.assign_object", f, products=list(storeys.values()), relating_object=building)
    inside: Dict[str, List[Any]] = {}
    for o in b.of_class("U", "C", "P"):
        inside.setdefault(o.parent or "", []).append(fill(make("IfcSpace", o.rid, LongName=CLASS_NAME[o.cls]), o))
    for parent, spaces in inside.items():
        ifcopenshell.api.run("aggregate.assign_object", f, products=spaces, relating_object=storeys.get(parent, building))
    zones = [fill(make("IfcSpatialZone", o.rid, LongName=CLASS_NAME[o.cls], ObjectType=CLASS_NAME[o.cls],
                       PredefinedType="USERDEFINED"), o) for o in b.of_class("A", "T", "E", "I")]
    if zones:
        f.create_entity("IfcRelReferencedInSpatialStructure", GlobalId=ifcopenshell.guid.new(), RelatedElements=zones,
                        RelatingStructure=site)
    return f


# ---------------------------------------------------------------- LADM
def to_ladm(b: ExportBuilding, rights: Sequence[Right] = ()) -> Dict[str, Any]:
    """Classes of ISO 19152 as plain JSON. The standard defines the classes but, as far as we know, no JSON encoding."""
    return {
        "note": f"Uses class names of ISO 19152 (LADM). Not a certified encoding. {NOTE}",
        "referenceSystem": f"EPSG:{b.epsg}" if b.epsg else "LOCAL", "heightReference": b.height_reference,
        "LA_BAUnit": [{"uID": o.rid, "name": b.name, "spatialUnits": [o.rid]} for o in b.of_class("U")],
        "LA_SpatialUnit": [{"suID": o.rid, "ulpinClass": o.cls, "dimension": "3D", "parent": o.parent,
                            "volume_m3": round(abs(float(o.mesh.volume)), 3),
                            "zRange": [round(float(z), 3) for z in o.mesh.bounds[:, 2]], **o.attributes} for o in b.objects],
        "LA_RRR": [{"rID": r.right_id, "type": r.right_type.value, "baUnit": r.rid, "share": r.uds_fraction,
                    "party": r.holder_pseudonym, "source": r.legal_act_ref} for r in rights]}


def rids_in_cityjson(document: Dict[str, Any]) -> List[str]:
    return list(document["CityObjects"])


def rids_in_ladm(document: Dict[str, Any]) -> List[str]:
    return [u["suID"] for u in document["LA_SpatialUnit"]]
