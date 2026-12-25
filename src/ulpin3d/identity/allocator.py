"""Allocation: gives an object its permanent ID, and refuses when it cannot do so safely."""
from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Sequence

import trimesh

from ulpin3d.evidence.sigma_propagation import EXACT
from ulpin3d.identity.grammar import format_rid
from ulpin3d.identity.ict import ICTDecision, ICTResult, ict_evaluate
from ulpin3d.identity.natural_key import VERSION, compute_nk
from ulpin3d.identity.placement import frame_for
from ulpin3d.identity.registry import RegistryStore
from ulpin3d.identity.spatial_address import compute_sa_cover
from ulpin3d.rights.statutes import get_statutory_anchor

STORED_CELLS = 512      # cell sizes that need more cells are not stored; they can be computed from the geometry
EDGE = {ICTDecision.SPLIT: "SPLIT_FROM", ICTDecision.MERGE: "MERGED_INTO"}


class AlreadyRegistered(ValueError):
    def __init__(self, rid: str):
        super().__init__(f"this shape is already registered as {rid}")
        self.rid = rid


class NeedsApproval(ValueError):
    """A model proposed the shape and no person has taken responsibility for it."""

    def __init__(self) -> None:
        super().__init__("a model proposed this shape. A person has to approve it, and their name is recorded")


class NeedsExaminer(ValueError):
    def __init__(self, result: ICTResult):
        super().__init__(f"an examiner has to decide: {result.details['reason']}")
        self.result = result


@dataclass
class AllocationResult:
    rid: str
    nk_digest: str
    nk_locator: str
    sa_cover: List[str]
    ict_result: str
    binding_record_hash: str
    version: int
    interior_point: tuple
    public_id: str


class ULPIN3DAllocator:
    def __init__(self, store: RegistryStore):
        self.store = store

    def find_registered(self, mesh: trimesh.Trimesh, cls: str, ulpin14: str, bld_seq: str,
                        geo_anchor: Optional[Sequence[float]] = None) -> Optional[str]:
        """ID of a registered object with this shape in this place, or None.

        Looks up what is near, then recomputes the natural key with the grid stored for each of those objects. A new
        survey of a registered flat is normally found this way (experiment E2).
        """
        geometry = _geometry(mesh, geo_anchor)
        for other in self.store.near(geometry, ulpin14, bld_seq, [cls]):
            if other["nk_parameters"].get("version") != VERSION:
                continue
            try:
                key = compute_nk(mesh, cls, geo_anchor, f"{ulpin14}/{bld_seq}", stored=other["nk_parameters"])
            except ValueError:
                continue
            if key.digest == other["nk_digest"]:
                return other["rid"]
        return None

    def allocate(self, ulpin14: str, cls: str, mesh: trimesh.Trimesh, evidence_class: str = "NONE",
                 plan_version: str = "V1.0", issuer_node_id: str = "MH", data_provenance: str = "SYNTHETIC",
                 bld_seq: str = "B0000", parent_rid: Optional[str] = None, legal_basis_status: Optional[str] = None,
                 spans: Optional[List[str]] = None, existing_rid: Optional[str] = None,
                 old_mesh: Optional[trimesh.Trimesh] = None, jurisdiction: str = "IN_MH",
                 legacy_system: Optional[str] = None, legacy_value: Optional[str] = None,
                 sanctioned_carpet_area_sqm: Optional[float] = None, private_area_sqm: Optional[float] = None,
                 geo_anchor: Optional[Sequence[float]] = None,
                 sigma: Optional[Dict[str, Any]] = None, height_reference: str = "UNKNOWN",
                 proposed_by: str = "person", approved_by: Optional[str] = None) -> AllocationResult:
        """Register an object, or a new version of `existing_rid` when the continuity test says it is the same object.

        `sigma` holds the standard errors of the geometry (see `PositionError`). An invented (SYNTHETIC) shape is exact
        by definition. For anything else a missing error stays missing.

        `proposed_by` says where the shape comes from: "person", "plan" or "model". What a model proposes needs `approved_by`.

        Raises ValueError for shapes that are not closed solids, AlreadyRegistered for a shape that is in the registry,
        NeedsApproval for a proposal of a model that nobody approved, and NeedsExaminer when the continuity test is undecided.
        Nothing is written in these cases.
        """
        approved_by = (approved_by or "").strip() or None
        if proposed_by == "model" and approved_by is None:
            raise NeedsApproval()
        if legal_basis_status is None:
            legal_basis_status = get_statutory_anchor(cls, jurisdiction).statutory_basis
        if sigma is None:
            sigma = EXACT.to_dict() if data_provenance == "SYNTHETIC" else {}

        nk = compute_nk(mesh, cls, geo_anchor, f"{ulpin14}/{bld_seq}")
        cover = compute_sa_cover(mesh, frame=frame_for(geo_anchor), max_cells=STORED_CELLS)
        ict = ict_evaluate(old_mesh, mesh, cls, cls, parent_rid, parent_rid)
        if ict.decision == ICTDecision.AMBIGUOUS:
            raise NeedsExaminer(ict)
        geometry = _geometry(mesh, geo_anchor, height_reference)

        with self.store.transaction():
            same_object = ict.decision == ICTDecision.CONTINUE and existing_rid is not None
            if same_object:
                rid = existing_rid
                public_id = self.store.resolve_rid(rid)["public_id"]
            else:
                registered = self.find_registered(mesh, cls, ulpin14, bld_seq, geo_anchor)
                if registered:
                    raise AlreadyRegistered(registered)
                seq = self.store.next_sequence(ulpin14, bld_seq, cls)
                rid = format_rid(ulpin14, bld_seq, cls, seq)
                public_id = self.store.insert_object(rid, cls, ulpin14, bld_seq, seq, issuer_node_id, data_provenance, parent_rid,
                                                     "ALLOCATED", legal_basis_status, spans, jurisdiction)
                if existing_rid:
                    self.store.insert_lineage_edge(existing_rid, rid, EDGE.get(ict.decision, "SUPERSEDES"))
            if legacy_system and legacy_value:
                self.store.insert_legacy_id(legacy_system, legacy_value, rid)
            version = self.store.append_binding_version(
                rid, nk.digest, nk.locator, cover, json.dumps(geometry), plan_version, evidence_class, sigma,
                sanctioned_carpet_area_sqm=sanctioned_carpet_area_sqm, private_area_sqm=private_area_sqm,
                nk_parameters=nk.parameters(), sign_off=approved_by)
            self.store.append_audit_log(rid, "REVISE" if same_object else "ALLOCATE", f"NODE_{issuer_node_id}", {
                "ict_decision": ict.decision.value, "reason": ict.details["reason"], "nk_digest": nk.digest,
                "version_num": version.version_num, "version_hash": version.this_hash, "public_id": public_id,
                "proposed_by": proposed_by, "approved_by": approved_by})

        return AllocationResult(rid, nk.digest, nk.locator, cover, ict.decision.value, version.this_hash,
                                version.version_num, nk.interior_point, public_id)


def _geometry(mesh: trimesh.Trimesh, geo_anchor: Optional[Sequence[float]], height_reference: str = "UNKNOWN") -> Dict[str, Any]:
    out: Dict[str, Any] = {"vertices": mesh.vertices.tolist(), "faces": mesh.faces.tolist(),
                           "volume": round(abs(float(mesh.volume)), 6), "height_reference": height_reference,
                           "crs": frame_for(geo_anchor).name if geo_anchor is not None else "LOCAL"}
    if geo_anchor is not None:
        out["origin"] = [float(v) for v in geo_anchor]
    return out
