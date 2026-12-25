"""Floor levels from point clouds (H2) and their comparison with the plan (T3)."""
import numpy as np
from ulpin3d.reconstruction.level_inferencer import CandidatePeak, LevelInferencer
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
