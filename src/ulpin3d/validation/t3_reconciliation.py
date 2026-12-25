"""T3: was it built as planned? Compares the approved model with a survey: storeys, outline, setback, height."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Tuple, Union

import numpy as np
import trimesh
from shapely.geometry import LineString, Point, Polygon

from ulpin3d.evidence.sigma_propagation import EXACT, PositionError
from ulpin3d.solids import footprint
from ulpin3d.validation.decision import P_FAIL, Decision, cannot_decide, decide, decide_within
from ulpin3d.validation.explain import ExplainObject, create_finding, from_decision
from ulpin3d.validation.policy import limit


# ---------------------------------------------------------------- which observed level is which planned level?
@dataclass(frozen=True)
class Alignment:
    offset: float                      # how much higher the whole survey sits
    pairs: List[Tuple[int, int]]       # (planned, observed)
    missing: List[int]                 # planned, not observed
    extra: List[int]                   # observed, not planned


def align_levels(planned: Sequence[float], observed: Sequence[float], max_offset: Optional[float] = None) -> Alignment:
    """Match two lists of heights that may differ by a common offset.

    Every offset that would bring some pair together is tried. The one with the most matches wins, then the smallest
    remaining differences, then the smallest offset. An offset of more than half a storey cannot be told apart from a
    missing floor, so `max_offset` stops there.
    """
    p, o = np.asarray(planned, float), np.asarray(observed, float)
    if len(p) == 0 or len(o) == 0:
        return Alignment(0.0, [], list(range(len(p))), list(range(len(o))))
    spacing = float(np.min(np.diff(np.sort(p)))) if len(p) > 1 else 3.0
    gate, reach = 0.45 * spacing, 0.5 * spacing if max_offset is None else max_offset

    def match(offset: float) -> Dict[int, int]:
        difference = np.abs(o[None, :] - offset - p[:, None])
        nearest, out = difference.argmin(axis=0), {}
        for j in np.argsort(difference.min(axis=0), kind="stable"):
            if difference[nearest[j], j] <= gate and int(nearest[j]) not in out:
                out[int(nearest[j])] = int(j)
        return out

    candidates = np.unique(np.round((o[None, :] - p[:, None]).ravel(), 3))
    candidates = np.append(candidates[np.abs(candidates) <= reach], 0.0)
    best, key = {}, None
    for d in candidates:
        found = match(float(d))
        rest = [o[j] - p[i] - d for i, j in found.items()]
        score = (-len(found), round(float(np.dot(rest, rest)), 6), abs(float(d)))
        if key is None or score < key:
            best, key, offset = found, score, float(d)
    if best:
        offset = float(np.median([o[j] - p[i] for i, j in best.items()]))
    return Alignment(offset, sorted(best.items()), [i for i in range(len(p)) if i not in best],
                     [j for j in range(len(o)) if j not in best.values()])


@dataclass
class LevelMatchResult:
    plan_level_id: str
    z_expected: Optional[float]
    z_observed: Optional[float]
    delta_z: Optional[float]           # after removing the common offset
    status: str                        # MATCH, SHIFTED, MISSING, EXTRA


class T3ReconciliationValidator:

    @staticmethod
    def match_levels(planned_levels: List[Tuple[str, float]], observed_peaks: Sequence[float],
                     sigma: Union[float, Sequence[float], None] = None, datum_sigma: Optional[float] = None,
                     roof_seen: bool = False, building_rid: str = "BLD-0001",
                     data_provenance: str = "SYNTHETIC") -> Tuple[List[LevelMatchResult], List[ExplainObject]]:
        """Compare planned and observed storey heights.

        `sigma` is the standard error of each observed level. `datum_sigma` is the error of the height reference, which
        moves all levels together. A wrong reference shows up once, as an offset of the building; storey heights are
        differences, so it cancels there. `roof_seen` says that the survey reached the top of the building: only then
        does a missing top floor count as evidence.

        A building has many storeys. Each is tested at a share of 5%, so that the chance of accusing a correct building stays
        at 5% as a whole.
        """
        def add(predicate: str, decision: Decision, name: str, text: str) -> None:
            findings.append(from_decision("T3", predicate, decision, f"{building_rid}_{name}" if name else building_rid,
                                          None, text, unit="m", data_provenance=data_provenance))

        findings: List[ExplainObject] = []
        if not planned_levels:
            return [], findings
        plan = sorted(planned_levels, key=lambda level: level[1])
        names, p = [n for n, _ in plan], [float(z) for _, z in plan]
        errors = None if sigma is None else np.broadcast_to(np.asarray(sigma, float), (len(observed_peaks),))
        order = np.argsort(np.asarray(observed_peaks, float), kind="stable")
        o = [float(observed_peaks[k]) for k in order]
        s: List[Optional[float]] = [None] * len(o) if errors is None else [float(errors[k]) for k in order]

        if not o:
            for name in names:
                add("T3_LEVEL_OBSERVED", cannot_decide("No level was observed."), name, "")
            return [LevelMatchResult(n, z, None, None, "MISSING") for n, z in plan], findings

        fit = align_levels(p, o)
        seen, storey = dict(fit.pairs), limit("storey_height_m")
        n = len(seen)
        known = [s[j] for j in seen.values()]
        mean_error = None if None in known or not n else math.sqrt(sum(e * e for e in known)) / n

        # 1. The building as a whole
        if n:
            whole = None if mean_error is None or datum_sigma is None else math.hypot(mean_error, datum_sigma)
            decision = decide_within(fit.offset, limit("building_offset_m"), whole) if whole is not None else cannot_decide(
                "The error of the height reference is not recorded, so an offset may come from the reference.")
            add("T3_BUILDING_OFFSET", decision, "", f"The whole building sits {fit.offset:+.2f} m from its planned height.")

        # 2. Storey heights: differences between neighbouring levels
        tested = sum(i in seen and i - 1 in seen for i in range(1, len(p)))
        for i in range(1, len(p)):
            if i in seen and i - 1 in seen:
                a, b = seen[i - 1], seen[i]
                change = (o[b] - o[a]) - (p[i] - p[i - 1])
                error = None if None in (s[a], s[b]) else math.hypot(s[a], s[b])
                add("T3_STOREY_HEIGHT", decide_within(change, storey, error, p_fail=P_FAIL / tested), names[i],
                    f"The storey below {names[i]} is {change:+.2f} m from its planned height.")

        # 3. Planned but not seen
        rest = lambda e: None if e is None or mean_error is None else math.hypot(e, mean_error)  # noqa: E731
        top = max(range(len(o)), key=o.__getitem__)
        for i in fit.missing:
            short = p[i] + fit.offset - o[top]
            if roof_seen and short > 0 and n:
                add("T3_LEVEL_MISSING", decide(short, storey, rest(s[top])), names[i],
                    f"{names[i]} was planned {short:.2f} m above the highest point of the building.")
            else:
                add("T3_LEVEL_MISSING", cannot_decide("The survey did not see this level. That does not prove it is missing."),
                    names[i], "")

        # 4. Seen but not planned
        for j in fit.extra:
            distance = min(abs(o[j] - fit.offset - z) for z in p)
            add("T3_EXTRA_LEVEL", decide(distance, storey, rest(s[j]) if n else None, p_fail=P_FAIL / len(o)), f"Z{o[j]:.2f}",
                f"A level at {o[j]:.2f} m is {distance:.2f} m from the nearest planned level.")

        results = []
        for i, (name, z) in enumerate(plan):
            if i in seen:
                d = o[seen[i]] - fit.offset - z
                results.append(LevelMatchResult(name, z, o[seen[i]], round(d, 3), "MATCH" if abs(d) <= storey else "SHIFTED"))
            else:
                results.append(LevelMatchResult(name, z, None, None, "MISSING"))
        results += [LevelMatchResult("EXTRA_OBSERVED", None, o[j], None, "EXTRA") for j in fit.extra]
        return results, findings

    @staticmethod
    def check_outline(planned: Polygon, observed: Polygon, rid: str, error: PositionError,
                      plan_error: PositionError = EXACT, data_provenance: str = "SYNTHETIC") -> ExplainObject:
        """No wall may stand outside the planned outline by more than the policy limit.

        Each wall is judged by its average distance outside the plan. With k walls, each one is tested at 5%/k, so the
        chance of a false alarm for the whole building stays at 5%.
        """
        ring = list(observed.exterior.coords)
        walls = [LineString(pair) for pair in zip(ring, ring[1:]) if math.dist(*pair) >= 0.5]
        out = [float(np.mean([planned.distance(w.interpolate(t, normalized=True)) for t in (0.1, 0.3, 0.5, 0.7, 0.9)]))
               for w in walls]
        if not out:
            return from_decision("T3", "T3_OUTLINE", cannot_decide("The outline has no walls."), rid, data_provenance=data_provenance)
        worst = max(out)
        decision = decide(worst, limit("outline_m"), plan_error.between(error, False), p_fail=P_FAIL / len(walls))
        return from_decision("T3", "T3_OUTLINE", decision, rid, text=f"One wall stands {worst:.2f} m outside the plan.",
                             unit="m", data_provenance=data_provenance)

    @staticmethod
    def check_setback(building: Polygon, parcel: Polygon, required_m: Union[float, Sequence[float]], rid: str,
                      building_error: PositionError, parcel_error: PositionError = EXACT,
                      data_provenance: str = "SYNTHETIC") -> List[ExplainObject]:
        """Distance from the building to each side of the parcel.

        `required_m` is one distance for all sides, or one per side in the order of the parcel outline. Outside the
        parcel the distance counts as negative. A required distance of 0 checks for building across the boundary.
        """
        ring = list(parcel.exterior.coords)
        sides = [LineString(pair) for pair in zip(ring, ring[1:])]
        required = [float(required_m)] * len(sides) if np.isscalar(required_m) else [float(v) for v in required_m]
        if len(required) != len(sides):
            raise ValueError(f"the parcel has {len(sides)} sides, but {len(required)} distances were given")
        beyond = [Point(c) for c in building.exterior.coords if not parcel.covers(Point(c))]
        found = []
        for k, (side, need) in enumerate(zip(sides, required), 1):
            crossing = [side.distance(c) for c in beyond if min(sides, key=lambda s: s.distance(c)) is side]
            distance = -max(crossing) if crossing else building.distance(side)
            decision = decide(distance, need, building_error.between(parcel_error, False), at_least=True,
                              p_fail=P_FAIL / len(sides))
            found.append(from_decision("T3", "T3_SETBACK", decision, rid, text=f"Side {k}: {distance:.2f} m to the boundary, "
                                       f"{need:.2f} m required.", unit="m", data_provenance=data_provenance))
        return found

    @staticmethod
    def compare_solids(planned: trimesh.Trimesh, observed: trimesh.Trimesh, rid: str, error: PositionError,
                       plan_error: PositionError = EXACT, data_provenance: str = "SYNTHETIC",
                       evidence_class: str = "NONE") -> List[ExplainObject]:
        """Top, bottom and outline of a registered solid against a surveyed one."""
        found = []
        vertical = plan_error.between(error, True)
        for name, k in (("BOTTOM", 0), ("TOP", 1)):
            change = float(observed.bounds[k][2] - planned.bounds[k][2])
            found.append(from_decision("T3", f"T3_{name}_HEIGHT", decide_within(change, limit("storey_height_m"), vertical), rid,
                                       text=f"The {name.lower()} is {change:+.2f} m from its planned height.", unit="m",
                                       data_provenance=data_provenance))
        a, b = footprint(planned), footprint(observed)
        found.append(T3ReconciliationValidator.check_outline(a, b, rid, error, plan_error, data_provenance))
        for f in found:
            f.evidence_class = evidence_class
        return found


def not_surveyed(rid: str, cls: str, needed: Sequence[str], available: Sequence[str], data_provenance: str) -> ExplainObject:
    seen = f"Only {', '.join(available)} is available. " if available else "No survey is linked to this object. "
    return create_finding("T3", "T3_AS_BUILT", "UNVERIFIABLE", rid, data_provenance=data_provenance,
                          recommendation=f"{seen}Checking class {cls} against the building needs one of: {', '.join(needed)}.")
