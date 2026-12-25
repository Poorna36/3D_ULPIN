"""IDs, rights and shapes survive an export to LADM classes, CityJSON and IFC."""
import os
import tempfile
import trimesh
from ulpin3d.identity.registry import RegistryStore
from ulpin3d.identity.allocator import ULPIN3DAllocator
from ulpin3d.rights.rrr_model import RRRStore, Right, RightType
from ulpin3d.evidence.ifc_reader import read_solids
from ulpin3d.identity.natural_key import compute_nk
from ulpin3d.rights.export import ExportBuilding, rids_in_cityjson, rids_in_ladm, to_cityjson, to_ifc, to_ladm


def test_cadastral_export_roundtrip_preserves_rids():
    tmp_base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".tmp"))
    os.makedirs(tmp_base, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=tmp_base) as tmpdir:
        reg_db = os.path.join(tmpdir, "registry.db")
        rrr_db = os.path.join(tmpdir, "rrr.db")
        
        reg_store = RegistryStore(db_path=reg_db)
        rrr_store = RRRStore(db_path=rrr_db)
        allocator = ULPIN3DAllocator(store=reg_store)

        # 1. Allocate real units using ULPIN3DAllocator
        mesh_u1 = trimesh.creation.box(extents=[10.0, 10.0, 3.0])
        mesh_u2 = trimesh.creation.box(extents=[10.0, 10.0, 3.0])
        mesh_u2.apply_translation([10.0, 0.0, 0.0])

        alloc_u1 = allocator.allocate(
            ulpin14="MH2700010001AA",
            cls="U",
            mesh=mesh_u1,
            bld_seq="B0001",
            issuer_node_id="MH"
        )
        alloc_u2 = allocator.allocate(
            ulpin14="MH2700010001AA",
            cls="U",
            mesh=mesh_u2,
            bld_seq="B0001",
            issuer_node_id="MH"
        )

        rid1 = alloc_u1.rid
        rid2 = alloc_u2.rid
        assert rid1 != rid2

        # 2. Bind Rights
        r1 = Right(
            right_id="RIGHT-001",
            rid=rid1,
            right_type=RightType.OWNERSHIP,
            holder_pseudonym="CITIZEN-ALPHA-77",
            uds_fraction=0.500,
            legal_basis_status="ENACTED",
            legal_act_ref="Maharashtra Apartment Ownership Act 1970 § 5",
            valid_from="2026-09-20T00:00:00Z"
        )
        r2 = Right(
            right_id="RIGHT-002",
            rid=rid2,
            right_type=RightType.OWNERSHIP,
            holder_pseudonym="CITIZEN-BETA-88",
            uds_fraction=0.500,
            legal_basis_status="ENACTED",
            legal_act_ref="Maharashtra Apartment Ownership Act 1970 § 5",
            valid_from="2026-09-20T00:00:00Z"
        )
        rrr_store.insert_right(r1)
        rrr_store.insert_right(r2)

        # 3. Export from the registry
        building = ExportBuilding.from_registry(reg_store, "MH2700010001AA", "B0001")
        expected = {rid1, rid2}
        ladm = to_ladm(building, [r1, r2])
        assert set(rids_in_ladm(ladm)) == expected
        assert {x["baUnit"] for x in ladm["LA_RRR"]} == expected
        assert set(rids_in_cityjson(to_cityjson(building))) == expected

        # 4. Another program can read the IFC file and recompute the registered key from the shape alone
        for solid in read_solids(to_ifc(building)):
            record = reg_store.resolve_rid(solid.name)
            assert solid.properties["RID"] == solid.name
            key = compute_nk(solid.mesh, "U", local_id="MH2700010001AA/B0001", stored=record["nk_parameters"])
            assert key.digest == record["current_nk"]["digest"]
