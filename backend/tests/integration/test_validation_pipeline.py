"""Every kind of planted defect is found by the rule named in its manifest, and a clean building raises none."""
import pytest

from ulpin3d.simulation.building_gen import generate_mz1_hero_tower
from ulpin3d.simulation.defect_injector import GENERATORS, DefectType
from ulpin3d.solids import footprint
from ulpin3d.evidence.sigma_propagation import EXACT
from ulpin3d.validation.explain import create_finding
from ulpin3d.validation.t1_geometry import T1GeometryValidator
from ulpin3d.validation.t2_topology import T2TopologyValidator
from ulpin3d.validation.t3_reconciliation import T3ReconciliationValidator
from ulpin3d.validation.triage import FindingRanker

PLAN = generate_mz1_hero_tower()


def check(building, plan=PLAN):
    """All geometric rules on a building model."""
    found, volumes = [], building.volumes
    inside = {level.label: [v for v in volumes if v.parent_label == level.label and v.cls in "UCP"]
              for level in building.get_by_class("L")}
    shell = building.get_by_class("B")[0]
    planned = {v.label: v for v in plan.volumes}
    for v in volumes:
        found += T1GeometryValidator.validate(v.label, v.mesh)
    for level in building.get_by_class("L"):
        found.append(T2TopologyValidator.check_containment(level.mesh, shell.mesh, level.label, shell.label))
        children = inside[level.label]
        if children:
            found.append(T2TopologyValidator.check_unassigned_space(level.mesh, [c.mesh for c in children], level.label))
        for i, a in enumerate(children):
            for b in children[i + 1:]:
                found.append(T2TopologyValidator.check_no_overlap(a.mesh, b.mesh, a.label, b.label))
            if a.label in planned and a.mesh.is_watertight and planned[a.label].mesh.is_watertight:
                found.append(T3ReconciliationValidator.check_outline(footprint(planned[a.label].mesh), footprint(a.mesh),
                                                                     a.label, EXACT))
    return found


def test_a_clean_building_raises_nothing():
    assert {f.status for f in check(PLAN)} == {"PASS"}


@pytest.mark.parametrize("kind", list(DefectType))
def test_every_defect_is_found_by_its_rule(kind):
    damaged, manifest = GENERATORS[kind](PLAN)
    failed = {f.predicate for f in check(damaged) if f.status == "FAIL"}
    assert manifest.expected_rule_failure in failed


def test_ranking_puts_failures_first_and_learns_from_decisions():
    findings = check(GENERATORS[DefectType.OVERLAP](PLAN)[0])
    ranker = FindingRanker()
    assert ranker.rank(findings, 1)[0].finding.predicate == "T2_NO_OVERLAP"
    # examiners who confirm only small overlaps must change the order
    small = create_finding("T2", "T2_NO_OVERLAP", "FAIL", "a", magnitude=0.1, limit=0.0, sigma=0.02, probability=0.0)
    large = create_finding("T2", "T2_NO_OVERLAP", "FAIL", "b", magnitude=5.0, limit=0.0, sigma=0.02, probability=0.0)
    assert not ranker.learn([(small, True)] * 100)                   # too few decisions
    assert ranker.learn([(small, True), (large, False)] * 100)
    assert ranker.rank([large, small])[0].finding is small
