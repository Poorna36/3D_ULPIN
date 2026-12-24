"""
Unit Tests for Rights Model (RRR) and Interoperability Exporters
Conforms to docs/specification/features.md and Phase 9.
"""
import json
import os
import pathlib
import tempfile

import jsonschema
import trimesh

from ulpin3d.rights.rrr_model import RRRStore, Right, RightType
from ulpin3d.rights.export import ExportBuilding, to_cityjson, to_ifc, to_ladm
from ulpin3d.simulation.building_gen import generate_bz1_hero_tower


def test_rrr_store_insertion_and_query():
    """RRRStore must insert and retrieve rights under SQLite."""
    tmp_base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".tmp"))
    os.makedirs(tmp_base, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=tmp_base) as tmpdir:
        db_path = os.path.join(tmpdir, "test_rights.db")
        store = RRRStore(db_path=db_path)

        right = Right(
            right_id="RIGHT-001",
            rid="SYNTHETIC0001A-B0001-U00001-A",
            right_type=RightType.OWNERSHIP,
            holder_pseudonym="CITIZEN_IND_98234",
            uds_fraction=0.05,
            legal_basis_status="ENACTED",
            legal_act_ref="Karnataka Act 45 of 2026, s. 3(2)",
            valid_from="2025-01-01"
        )
        store.insert_right(right)

        fetched = store.get_rights_for_rid("SYNTHETIC0001A-B0001-U00001-A")
        assert len(fetched) == 1
        assert fetched[0].right_type == RightType.OWNERSHIP
        assert fetched[0].uds_fraction == 0.05


def test_exports_are_valid_and_contain_every_shape():
    """CityJSON follows the official 2.0 schema, and every solid keeps its volume in CityJSON and in IFC."""
    from ulpin3d.evidence.ifc_reader import read_solids
    building = ExportBuilding.from_structure(generate_bz1_hero_tower())
    volumes = {o.rid: abs(float(o.mesh.volume)) for o in building.objects}

    document = to_cityjson(building)
    schema = json.loads((pathlib.Path(__file__).parents[1] / "data" / "cityjson.min.schema.json").read_text())
    jsonschema.Draft7Validator(schema).validate(document)
    assert document["metadata"]["referenceSystem"].endswith("/32643")
    for rid, thing in document["CityObjects"].items():
        faces = [ring for surface in thing["geometry"][0]["boundaries"][0] for ring in surface]
        solid = trimesh.Trimesh([[c * 0.001 for c in v] for v in document["vertices"]], faces, process=False)
        assert abs(solid.volume - volumes[rid]) < 1e-3 * volumes[rid]

    model = to_ifc(building)
    kinds = ("IfcSite", "IfcBuilding", "IfcBuildingStorey", "IfcSpace", "IfcSpatialZone")
    read = {s.name: abs(float(s.mesh.volume)) for s in read_solids(model, kinds) if s.mesh is not None}
    assert read.keys() == volumes.keys() and all(abs(read[r] - volumes[r]) < 1e-6 * volumes[r] for r in read)
    assert model.by_type("IfcProjectedCRS")[0].Name == "EPSG:32643"

    right = Right(right_id="RIGHT-001", rid="BZ1-U1", right_type=RightType.OWNERSHIP, holder_pseudonym="CITIZEN_77",
                  uds_fraction=0.1, legal_basis_status="ENACTED", legal_act_ref="test", valid_from="2025-01-01")
    ladm = to_ladm(building, [right])
    assert len(ladm["LA_SpatialUnit"]) == len(volumes) and ladm["LA_RRR"][0]["share"] == 0.1
