"""The conformance suite passes, and its counts are the published ones."""
from ulpin3d.identity.conformance import run_conformance_suite


def test_full_conformance_suite():
    report = run_conformance_suite(trials=100)
    assert report.overall_passed, report.details
    assert report.check_symbol == {"wrong_character": (0, 45_360), "swapped_neighbours": (72, 45_360)}
