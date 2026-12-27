"""Run the checks T0 to T4 on a registered object.

Every requested tier reports something. A check that has nothing to work with says UNVERIFIABLE and names what is
missing; it is never left out and never counted as a pass.
"""
from __future__ import annotations

from typing import Any, Callable, Dict, List, Optional, Sequence

import numpy as np

from ulpin3d.evidence.sigma_propagation import PositionError
from ulpin3d.identity.placement import frame_for, mesh_of, placed_mesh
from ulpin3d.identity.registry import RegistryStore
from ulpin3d.rights.rrr_model import RRRStore
from ulpin3d.rights.statutes import get_statutory_anchor
from ulpin3d.solids import footprint
from ulpin3d.validation.decision import overall
from ulpin3d.validation.explain import ExplainObject, create_finding
from ulpin3d.validation.policy import evidence_for
from ulpin3d.validation.t0_integrity import T0IntegrityValidator
from ulpin3d.validation.t1_geometry import T1GeometryValidator
from ulpin3d.validation.t2_topology import CONFLICTS, T2TopologyValidator
from ulpin3d.validation.t3_reconciliation import T3ReconciliationValidator, not_surveyed
from ulpin3d.validation.t4_admin import T4AdminValidator

TIERS = ("T0", "T1", "T2", "T3", "T4")


def _frame(geometry: Dict[str, Any]) -> str:
    return frame_for(geometry.get("origin")).name


class ObjectChecker:
    def __init__(self, store: RegistryStore, rights: RRRStore, rid: str):
        self.store, self.rights, self.rid = store, rights, rid
        self.record = store.resolve_rid(rid, include_geometry=True)
        if self.record is None:
            raise KeyError(rid)
        geometry = self.record.get("geometry") or {}
        self.geometry = geometry if geometry.get("vertices") and geometry.get("faces") else None
        self.error = PositionError.from_dict(self.record.get("sigma"))
        self.provenance = self.record["data_provenance"]
        self.observations = store.observations(rid)

    def _open(self, tier: str, predicate: str, text: str) -> ExplainObject:
        return create_finding(tier, predicate, "UNVERIFIABLE", self.rid, recommendation=text, data_provenance=self.provenance)

    # ---------------------------------------------------------------- tiers
    def t0(self) -> List[ExplainObject]:
        return T0IntegrityValidator.validate(self.rid, self.provenance, (self.geometry or {}).get("crs"), self.geometry,
                                             self.store.get_lineage(self.rid)["chain_integrity_valid"])

    def t1(self) -> List[ExplainObject]:
        if not self.geometry:
            return [self._open("T1", "T1_VALID_MESH", "No geometry is recorded.")]
        return T1GeometryValidator.validate(self.rid, mesh_of(self.geometry), self.provenance)

    def t2(self) -> List[ExplainObject]:
        if not self.geometry:
            return [self._open("T2", "T2_NO_OVERLAP", "No geometry is recorded.")]
        r, me, found = self.record, placed_mesh(self.geometry), []
        others = self.store.near(self.geometry, r["parent_ulpin"], r["bld_seq"], list(CONFLICTS[r["cls"]]), 1.0, self.rid)
        above = self.store.ancestors(self.rid)
        # A parking bay shares all its space with its basement. That is containment, checked below, not an overlap.
        others = [o for o in others if _frame(o["geometry"]) == _frame(self.geometry) and o["rid"] not in above
                  and self.rid not in self.store.ancestors(o["rid"])]
        for other in others:
            found.append(T2TopologyValidator.check_no_overlap(
                me, placed_mesh(other["geometry"]), self.rid, other["rid"], self.error, PositionError.from_dict(other["sigma"]),
                data_provenance=self.provenance, neighbours=len(others)))
        if not found:
            found.append(self._open("T2", "T2_NO_OVERLAP", "Nothing is registered nearby, so there is nothing to compare with."))
        parent = self.store.resolve_rid(r["parent_rid"], include_geometry=True) if r["parent_rid"] else None
        if parent and parent.get("geometry") and _frame(parent["geometry"]) == _frame(self.geometry):
            inside = T2TopologyValidator.check_containment(
                me, placed_mesh(parent["geometry"]), self.rid, parent["rid"], self.error,
                PositionError.from_dict(parent.get("sigma")), data_provenance=self.provenance)
            if inside.status == "FAIL" and r["cls"] in "ETI" and parent["cls"] == "S":
                # A tunnel or viaduct may cross several parcels, but the record has to name them.
                inside.status = "UNVERIFIABLE" if r["spans"] else "WARN"
                inside.recommendation += (" It crosses other parcels whose shapes are not registered." if r["spans"]
                                          else " Name the other parcels it crosses (spans).")
            found.append(inside)
        elif r["cls"] != "S":
            found.append(self._open("T2", "T2_CONTAINMENT", "No parent object with a geometry is recorded."))
        return found

    def t3(self, observation_id: Optional[int] = None) -> List[ExplainObject]:
        """Registered shape against the newest usable survey, or against one given survey."""
        needed = evidence_for(self.record["cls"])
        surveys = [o for o in self.observations if observation_id in (None, o["observation_id"])]
        usable = [o for o in surveys if o["evidence_class"] in needed]
        if not usable or not self.geometry:
            available = sorted({o["evidence_class"] for o in surveys})
            return [not_surveyed(self.rid, self.record["cls"], needed, available, self.provenance)]
        seen = usable[0]
        if _frame(seen["geometry"]) != _frame(self.geometry):
            return [self._open("T3", "T3_AS_BUILT", "The survey and the registered shape have no common coordinate system.")]
        return T3ReconciliationValidator.compare_solids(
            placed_mesh(self.geometry), placed_mesh(seen["geometry"]), self.rid, PositionError.from_dict(seen["sigma"]),
            self.error, seen["data_provenance"], seen["evidence_class"])

    def t4(self) -> List[ExplainObject]:
        r = self.record
        anchor = get_statutory_anchor(r["cls"], r["jurisdiction"])
        found = [T4AdminValidator.check_legal_basis(self.rid, anchor.statutory_basis, anchor.citation, self.provenance)]
        if r["cls"] not in "BU" or r["jurisdiction"] == "SANDBOX":
            return found
        flats = self.store.building_objects(r["parent_ulpin"], r["bld_seq"], "U")
        shares = {f: sum(x.uds_fraction for x in self.rights.get_rights_for_rid(f) if x.right_type.value == "OWNERSHIP")
                  for f in flats}
        recorded = {f: s for f, s in shares.items() if s > 0}
        building = f"{r['parent_ulpin']}-{r['bld_seq']}"
        found.append(T4AdminValidator.check_uds_sum(building, list(recorded.values()), len(flats) - len(recorded), self.provenance))
        if r["jurisdiction"] == "IN_KA":
            areas = {f: self.store.resolve_rid(f).get("private_area_sqm") for f in recorded}
            found.append(T4AdminValidator.check_uds_values(building, recorded, areas, self.provenance))
        if r["cls"] == "U":
            found.append(self.carpet_area())
        return found

    def carpet_area(self) -> ExplainObject:
        """Approved carpet area against the newest survey, or against the registered shape when there is no survey."""
        survey = next((o for o in self.observations if o["evidence_class"] in evidence_for("U")), None)
        geometry, error = (survey["geometry"], PositionError.from_dict(survey["sigma"])) if survey else (self.geometry, self.error)
        area, walls = floor_area(geometry)
        found = T4AdminValidator.check_carpet_area(self.rid, self.record.get("sanctioned_carpet_area_sqm"), area, walls, error,
                                                   self.provenance)
        found.evidence_class = survey["evidence_class"] if survey else "NONE"
        return found

    # ---------------------------------------------------------------- everything together
    def run(self, tiers: Sequence[str] = TIERS) -> Dict[str, Any]:
        checks: Dict[str, Callable[[], List[ExplainObject]]] = {t: getattr(self, t.lower()) for t in TIERS}
        results = []
        for tier in TIERS:
            if tier in tiers:
                findings = checks[tier]()
                results.append({"tier": tier, "status": overall(f.status for f in findings), "findings": findings})
        return {"rid": self.rid, "overall_status": overall(r["status"] for r in results), "tier_results": results,
                "evidence_sufficiency": {
                    "available": sorted({o["evidence_class"] for o in self.observations}),
                    "required_for_full_pass": evidence_for(self.record["cls"]),
                    "unverifiable_checks": sorted({f.predicate for r in results for f in r["findings"]
                                                   if f.status == "UNVERIFIABLE"})}}


def floor_area(geometry: Optional[Dict[str, Any]]) -> tuple[Optional[float], List[float]]:
    """Floor area of an upright solid and the lengths of its walls. (None, []) when the shape has no floor."""
    if not geometry:
        return None, []
    outline = footprint(mesh_of(geometry))
    if outline.is_empty:
        return None, []
    ring = np.asarray(outline.exterior.coords)
    return float(outline.area), [float(v) for v in np.linalg.norm(np.diff(ring, axis=0), axis=1)]
