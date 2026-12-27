"""T4: do the rights add up?"""
from __future__ import annotations

import math
from typing import Any, Dict, List, Optional, Sequence

from ulpin3d.evidence.sigma_propagation import PositionError
from ulpin3d.validation.decision import cannot_decide, decide_within
from ulpin3d.validation.explain import ExplainObject, create_finding, from_decision
from ulpin3d.validation.policy import limit

OPEN_SPACE_SHARE = 0.33      # Karnataka Act 45 of 2026, s. 2(cc), unless the deed says otherwise


def private_area(carpet: float, walls_and_balcony: float = 0.0, open_space: float = 0.0,
                 open_share: float = OPEN_SPACE_SHARE) -> float:
    """Private area under s. 2(cc) of the Karnataka Act of 2026, in square metres.

    Carpet area + external walls and exclusive balcony + 33% (or the share in the deed) of any terrace, garden or open
    space sold with the flat.
    """
    if min(carpet, walls_and_balcony, open_space) < 0 or not 0 <= open_share <= 1:
        raise ValueError("areas cannot be negative, and the share must be between 0 and 1")
    return carpet + walls_and_balcony + open_share * open_space


def undivided_shares(private_areas: Sequence[float]) -> List[float]:
    """Share of each flat in the common areas: its private area divided by the total (s. 3(2) of the same Act)."""
    total = math.fsum(private_areas)
    if total <= 0 or min(private_areas) < 0:
        raise ValueError("private areas must be positive")
    return [a / total for a in private_areas]


def _decimals(value: float) -> int:
    text = f"{value:.10f}".rstrip("0")
    return len(text.split(".")[1])


class T4AdminValidator:

    @staticmethod
    def check_uds_sum(building_rid: str, uds_fractions: List[float], missing: int = 0,
                      data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """The undivided shares of all flats of a building add up to 100%.

        The tolerance is what rounding explains: half of the last recorded digit for each share. `missing` is the number
        of flats without a recorded share.
        """
        if not uds_fractions or missing:
            text = (f"{missing} of {missing + len(uds_fractions)} flats have no recorded share." if uds_fractions
                    else "No undivided share is recorded for this building.")
            return create_finding("T4", "T4_UDS_SUM", "UNVERIFIABLE", building_rid, recommendation=text,
                                  data_provenance=data_provenance)
        total = math.fsum(uds_fractions)
        digits = max(_decimals(v) for v in uds_fractions)
        rounding = min(limit("share_total_rounding") * 10.0 ** -digits * len(uds_fractions), 0.005)
        ok = abs(total - 1) <= rounding + 1e-9
        return create_finding("T4", "T4_UDS_SUM", "PASS" if ok else "FAIL", building_rid, magnitude=abs(total - 1),
                              limit=round(rounding, 10), data_provenance=data_provenance,
                              recommendation=f"The shares of {len(uds_fractions)} flats add up to {total:.4%}.")

    @staticmethod
    def check_uds_values(building_rid: str, recorded: Dict[str, float], private_areas: Dict[str, Optional[float]],
                         data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """Karnataka only: each recorded share equals private area / total private area.

        In Maharashtra the share is whatever the declaration says, so there is nothing to recompute.
        """
        unknown = [r for r in recorded if not private_areas.get(r)]
        if unknown or not recorded:
            return create_finding("T4", "T4_UDS_VALUE", "UNVERIFIABLE", building_rid, data_provenance=data_provenance,
                                  recommendation=f"The private area of {len(unknown)} of {len(recorded)} flats is not recorded.")
        rids = list(recorded)
        expected = dict(zip(rids, undivided_shares([private_areas[r] for r in rids])))
        worst = max(rids, key=lambda r: abs(recorded[r] - expected[r]))
        rounding = 0.5 * 10.0 ** -max(_decimals(v) for v in recorded.values())
        difference = abs(recorded[worst] - expected[worst])
        ok = difference <= rounding + 1e-9
        return create_finding("T4", "T4_UDS_VALUE", "PASS" if ok else "FAIL", building_rid, None if ok else worst,
                              magnitude=difference, limit=rounding, data_provenance=data_provenance,
                              recommendation="Every share follows from the private areas." if ok else
                              f"The recorded share is {recorded[worst]:.4%}. The private areas give {expected[worst]:.4%}.")

    @staticmethod
    def check_carpet_area(rid: str, approved_m2: Optional[float], measured_m2: Optional[float], wall_lengths: Sequence[float],
                          error: PositionError, data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """The floor area differs from the approved one by at most the contract limit.

        Moving a wall of length L by d changes the area by L·d, so with independent walls the error of the area is
        sigma · sqrt(sum of L²).
        """
        if not approved_m2 or not measured_m2:
            return from_decision("T4", "T4_CARPET_AREA", cannot_decide(
                "No approved carpet area is recorded." if not approved_m2 else "The floor area cannot be measured."), rid,
                data_provenance=data_provenance)
        sigma = None if error.xy is None else error.xy * math.sqrt(math.fsum(w * w for w in wall_lengths))
        change = measured_m2 - approved_m2
        return from_decision("T4", "T4_CARPET_AREA", decide_within(change, limit("carpet_area_change") * approved_m2, sigma), rid,
                             text=f"The floor area is {change:+.2f} m² ({change / approved_m2:+.1%}) from the approved area.",
                             unit="m²", data_provenance=data_provenance)

    @staticmethod
    def check_legal_basis(rid: str, status: str, citation: str, data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """Is there a law that lets this kind of volume be registered on its own?"""
        verdict, text = {"ENACTED": ("PASS", "Legal basis"), "SANDBOX": ("PASS", "Invented model")}.get(
            status, ("UNVERIFIABLE", {"RESTRICTION": "The law limits use here but creates no property unit",
                                      "UNVERIFIED": "The provision was not read or could not be confirmed"}.get(
                                          status, "Assumed. No law was found that lets this volume be registered on its own")))
        return create_finding("T4", "T4_LEGAL_BASIS", verdict, rid, recommendation=f"{text}: {citation}.",
                              data_provenance=data_provenance)

    @staticmethod
    def check_orphan_rights(rights: List[Dict[str, Any]], registered_rids: set,
                            data_provenance: str = "SYNTHETIC") -> List[ExplainObject]:
        """Every right belongs to an object that exists."""
        found = []
        for r in rights:
            rid, ok = r.get("rid", ""), r.get("rid", "") in registered_rids
            found.append(create_finding("T4", "T4_NO_ORPHAN_RIGHT", "PASS" if ok else "FAIL", rid, data_provenance=data_provenance,
                                        recommendation=f"Right {r.get('right_id', 'UNKNOWN')} belongs to "
                                        f"{'a registered object' if ok else 'an object that is not registered'}."))
        return found
