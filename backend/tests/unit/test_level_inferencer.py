"""Floor levels from point clouds (H2) and their comparison with the plan (T3)."""
import numpy as np
import pytest

from ulpin3d.reconstruction.level_inferencer import CandidatePeak, LevelInferencer, find_storeys
from ulpin3d.simulation.sensor_sim import scan_of_storeys
from ulpin3d.validation.t3_reconciliation import T3ReconciliationValidator


def test_peak_extraction_from_point_cloud():
    rng = np.random.default_rng(42)
    # Generate 3 distinct floor slab point clusters at z = 3.0m, 6.2m, 9.4m
    n_per_floor = 100
    pts_f1 = np.column_stack([rng.uniform(0, 10, n_per_floor), rng.uniform(0, 10, n_per_floor), rng.normal(3.0, 0.02, n_per_floor)])
    pts_f2 = np.column_stack([rng.uniform(0, 10, n_per_floor), rng.uniform(0, 10, n_per_floor), rng.normal(6.2, 0.02, n_per_floor)])
    pts_f3 = np.column_stack([rng.uniform(0, 10, n_per_floor), rng.uniform(0, 10, n_per_floor), rng.normal(9.4, 0.02, n_per_floor)])
    cloud = np.vstack([pts_f1, pts_f2, pts_f3])

    peaks = LevelInferencer.extract_peaks(cloud, bin_size=0.05, min_density=15)
    assert len(peaks) == 3
    peak_z_vals = [p.z for p in peaks]
    assert any(abs(z - 3.0) < 0.10 for z in peak_z_vals)
    assert any(abs(z - 6.2) < 0.10 for z in peak_z_vals)
    assert any(abs(z - 9.4) < 0.10 for z in peak_z_vals)


def test_levels_are_compared_with_the_plan():
    """Level 2 sits 22 cm too high, level 3 was barely seen, level 4 was not seen."""
    peaks = [CandidatePeak(z=3.01, density=80.0, n_points=80, sigma=0.01),
             CandidatePeak(z=6.22, density=65.0, n_points=65, sigma=0.01),
             CandidatePeak(z=9.00, density=5.0, n_points=5, sigma=None)]
    plan = [("L1", 3.0), ("L2", 6.0), ("L3", 9.0), ("L4", 12.0)]
    results, findings = T3ReconciliationValidator.match_levels(plan, [p.z for p in peaks], [p.sigma for p in peaks], 0.01)
    assert [r.status for r in results] == ["MATCH", "SHIFTED", "MATCH", "MISSING"]
    storeys = {f.rid_a[-2:]: f.status for f in findings if f.predicate == "T3_STOREY_HEIGHT"}
    assert storeys == {"L2": "FAIL", "L3": "UNVERIFIABLE"}       # too few points never pass
    assert next(f for f in findings if f.predicate == "T3_LEVEL_MISSING").status == "UNVERIFIABLE"


def test_a_level_with_few_points_has_no_error_estimate():
    z = np.concatenate([np.full(200, 3.0), np.full(12, 6.0)]) + np.random.default_rng(0).normal(0, 0.01, 212)
    peaks = LevelInferencer.extract_peaks(np.column_stack([z, z, z]), min_density=5, sensor_sigma=0.03)
    assert [p.sigma is None for p in peaks] == [False, True]
    assert peaks[0].sigma >= 0.03                                # more points do not remove the sensor's own error


@pytest.mark.parametrize("slab, noise", [(0.12, 0.01), (0.15, 0.02), (0.3, 0.04), (1.0, 0.02), (0.15, 0.10)])
def test_floors_are_told_apart_from_ceilings_and_tables(slab, noise):
    """Also with a suspended ceiling (1 m) and with a phone scan (10 cm) that cannot separate the two sides of a slab."""
    for seed in range(4):
        rng = np.random.default_rng(seed)
        true = np.concatenate([[0.0], np.cumsum(rng.uniform(2.9, 3.8, rng.integers(1, 8)))])
        found = find_storeys(scan_of_storeys(list(true), rng, storey=3.2, slab=slab, noise=noise), noise)
        assert len(found.floors) == len(true) and not found.reason
        for level, z in zip(found.floors, true):
            assert abs(level.z - z) < (3 * level.sigma if level.sigma else slab)


def test_the_roof_is_not_a_floor():
    rng = np.random.default_rng(0)
    rooms = scan_of_storeys([0.0, 3.0], rng)
    roof = np.column_stack([rng.uniform(0, 20, 15000), rng.uniform(0, 12, 15000), rng.normal(6.0, 0.02, 15000)])
    found = find_storeys(np.vstack([rooms, roof]), 0.02)
    assert [round(v.z) for v in found.floors] == [0, 3] and round(found.levels[-1].z) == 6


def test_a_scan_that_shows_no_storeys_says_so():
    rng = np.random.default_rng(0)
    slope = rng.uniform(0, 100, (20000, 3)) * [1, 1, 0.2]
    assert find_storeys(slope, 0.02).floors == [] and "No level" in find_storeys(slope, 0.02).reason
    assert "only 10 points" in find_storeys(slope[:10], 0.02).reason
