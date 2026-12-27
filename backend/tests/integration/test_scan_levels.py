"""POST /levels/find: storeys in an uploaded scan, compared with the plan."""
import io

import laspy
import numpy as np
import pytest
from fastapi.testclient import TestClient

from ulpin3d.api.main import app
from ulpin3d.simulation.sensor_sim import scan_of_storeys

client = TestClient(app)


def scan(floors, noise=0.01, **more):
    points = scan_of_storeys(floors, np.random.default_rng(1), noise=noise, **more) + [274_800, 4_603_100, 180.0]      # as in a real file
    las = laspy.LasData(laspy.LasHeader(point_format=3, version="1.2"))
    las.header.offsets, las.header.scales = points.min(axis=0), [0.001] * 3
    las.x, las.y, las.z = points.T
    file = io.BytesIO()
    las.write(file, do_compress=True)
    return file.getvalue()


def find(data, **form):
    return client.post("/levels/find", files={"scan": ("scan.laz", data)}, data={"height_error_m": 0.01, "reference_error_m": 0.01} | form)


def test_a_building_like_its_plan_passes():
    r = find(scan([0, 3, 6, 9]), planned="0, 3.0; 6 9").json()
    assert r["floors"] == 4 and r["tier_result"]["status"] == "PASS" and "was not checked" in r["note"]
    assert [round(v["z"]) for v in r["levels"] if v["kind"] == "floor"] == [180, 183, 186, 189]


def test_an_extra_storey_and_a_moved_one_are_proven():
    found = find(scan([0, 3, 6.4, 9.4, 12.4]), planned="0 3 6 9").json()
    failed = {f["predicate"] for f in found["tier_result"]["findings"] if f["status"] == "FAIL"}
    assert found["floors"] == 5 and failed == {"T3_STOREY_HEIGHT", "T3_EXTRA_LEVEL"}


def test_a_storey_the_scan_did_not_reach_stays_open():
    found = find(scan([0, 3]), planned="0 3 6").json()["tier_result"]
    assert found["status"] == "UNVERIFIABLE"
    assert not [f for f in found["findings"] if f["status"] in ("FAIL", "WARN")]


def test_without_a_plan_there_is_no_verdict():
    r = find(scan([0, 3])).json()
    assert r["floors"] == 2 and r["tier_result"] is None and r["note"] == "2 floors found."


@pytest.mark.parametrize("form", [{"planned": "0, three"}, {"planned": "0 1 2"}, {"planned": "3 0"}, {"height_error_m": 0}, {"planned": "0 nan 6"}])
def test_impossible_entries_are_refused(form):
    assert find(scan([0]), **form).status_code == 422


def test_other_files_are_refused():
    assert "not a readable LAS" in find(b"hello").json()["detail"]


def test_a_read_only_server_takes_no_scans(monkeypatch):
    monkeypatch.setenv("ULPIN_READ_ONLY", "1")
    assert find(b"hello").status_code == 403
