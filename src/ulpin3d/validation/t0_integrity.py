"""T0: is the record complete enough to be checked at all?"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from ulpin3d.validation.explain import ExplainObject, create_finding

VALID_PROVENANCE_TAGS = {"REAL", "PROXY", "SYNTHETIC", "REAL-FOREIGN", "REAL-OWN"}
HEIGHT_REFERENCES = {"MSL", "ELLIPSOID", "GROUND"}


class T0IntegrityValidator:

    @staticmethod
    def validate(rid: str, data_provenance: Optional[str], crs: Optional[str], geometry: Optional[Dict[str, Any]],
                 chain_valid: Optional[bool] = None) -> List[ExplainObject]:
        """Source label, coordinate system, geometry, height reference and version chain."""
        findings: List[ExplainObject] = []

        def add(predicate: str, ok: Optional[bool], good: str, bad: str) -> None:
            status = "UNVERIFIABLE" if ok is None else "PASS" if ok else "FAIL"
            findings.append(create_finding("T0", predicate, status, rid, recommendation=good if ok else bad,
                                           data_provenance=data_provenance or "UNKNOWN"))

        add("T0_PROVENANCE_PRESENT", (data_provenance or "").upper() in VALID_PROVENANCE_TAGS,
            f"The source is labelled {data_provenance}.", f"Add a source label: {', '.join(sorted(VALID_PROVENANCE_TAGS))}.")
        crs = (crs or "").strip()
        add("T0_CRS_VALID", None if crs == "LOCAL" else bool(crs), f"Coordinate system: {crs}.",
            "The object has no place on the map, so it can only be compared inside its own building."
            if crs == "LOCAL" else "No coordinate system is recorded.")
        add("T0_GEOMETRY_NON_NULL", bool(geometry), "A geometry is recorded.", "No geometry is recorded.")
        if geometry:
            reference = geometry.get("height_reference")
            add("T0_HEIGHT_REFERENCE", True if reference in HEIGHT_REFERENCES else None, f"Heights refer to: {reference}.",
                "It is not recorded what the heights refer to. In India sea level and the ellipsoid differ by tens of metres.")
        if chain_valid is not None:
            add("T0_VERSION_CHAIN", chain_valid, "The hash chain of all versions is intact.",
                "A stored version was changed after it was written.")
        return findings
