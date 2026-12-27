"""M4: floor counts are ranges with a promise, and the model may decline to answer."""
import math

import numpy as np
import pytest

from ulpin3d.reconstruction.floor_count import FloorCounter, FloorRange, by_storey_height, conformal_quantile


def test_the_limit_covers_the_promised_share():
    rng = np.random.default_rng(0)
    share = [np.mean(rng.random(1000) <= conformal_quantile(rng.random(99), 0.05)) for _ in range(400)]
    assert 0.94 < np.mean(share) < 0.97
    assert math.isinf(conformal_quantile(rng.random(18), 0.05))          # 18 buildings can never support 95%


def test_low_buildings_get_an_answer_and_towers_do_not():
    counter = FloorCounter.default()
    house, tower = counter.count(7.7, 90.0), counter.count(75.0, 700.0)
    assert not house.abstains and house.low <= 2 <= house.high
    assert tower.abstains and str(tower) == "cannot tell"
    assert "among the calibration buildings" in counter.count(900.0, 700.0).reason


@pytest.mark.parametrize("seen, planned, status", [
    (FloorRange(2, 2, 2), 2, "PASS"), (FloorRange(2, 3, 2), 2, "UNVERIFIABLE"), (FloorRange(2, 3, 2), 5, "FAIL"),
    (FloorRange(11, None, None), 8, "FAIL"), (FloorRange(11, None, None), 20, "UNVERIFIABLE"),
    (FloorRange(None, None, 9, "no"), 9, "UNVERIFIABLE")])
def test_comparison_with_the_plan(seen, planned, status):
    assert seen.agrees_with(planned).status == status


def test_too_few_local_buildings_mean_no_promise():
    height = np.linspace(4, 20, 30)
    local = FloorCounter.default().adapt(height, np.full(30, 120.0), by_storey_height(height), "test")
    assert all(math.isinf(v) for v in local.limits) and local.count(10.0, 120.0).abstains
