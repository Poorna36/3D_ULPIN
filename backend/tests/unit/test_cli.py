"""The command `ulpin3d` says the same as the server, and refuses what it cannot read."""
import json

import laspy
import numpy as np
import pytest
from fastapi.testclient import TestClient

from ulpin3d import cli
from ulpin3d.api.main import app
from ulpin3d.compute.register import listed
from ulpin3d.evidence.plan_parser import DXFParser
from ulpin3d.paths import ROOT

EXAMPLE = ROOT / "backend" / "examples" / "storey.json"


def run(capsys, *argv):
    code = cli.main([str(a) for a in argv])
    out = capsys.readouterr()
    return code, out.out, out.err


@pytest.mark.parametrize("error, code, word", [("0.10", 0, "UNVERIFIABLE"), ("0.02", 1, "FAIL"), (None, 0, "UNVERIFIABLE")])
def test_check_needs_proof_for_a_violation(capsys, error, code, word):
    got, out, _ = run(capsys, "check", "2.90", "--at-least", "3.00", *(["--error", error] if error else []))
    assert (got, out.split(":")[0]) == (code, word)


def test_check_passes_and_answers_as_json(capsys):
    code, out, _ = run(capsys, "check", "9.0", "--at-most", "10", "--error", "0.02", "--json")
    assert code == 0 and json.loads(out)["status"] == "PASS"


def test_flats_gives_the_answer_of_the_server(capsys):
    code, out, _ = run(capsys, "flats", EXAMPLE, "--json")
    answer = TestClient(app).post("/units/propose", json=json.loads(EXAMPLE.read_text(encoding="utf-8"))).json()
    assert code == 0 and [u["rooms"] for u in json.loads(out)[0]["units"]] == [u["rooms"] for u in answer["units"]]
    assert "person has to approve" in run(capsys, "flats", EXAMPLE)[1]


def test_flats_reads_a_drawing(capsys, tmp_path):
    plan = tmp_path / "plan.dxf"
    DXFParser.create_synthetic_dxf(str(plan), [{"points": [(x, 0), (x + 8, 0), (x + 8, 6), (x, 6)]} for x in (0, 8.2)])
    code, out, err = run(capsys, "flats", plan, "--json")
    assert code == 0 and sum(len(u["rooms"]) for u in json.loads(out)[0]["units"]) == 2, err


def test_storeys_finds_the_floors_of_a_scan(capsys, tmp_path):
    rng = np.random.default_rng(1)
    layers = [np.column_stack([rng.uniform(0, 12, 6000), rng.uniform(0, 9, 6000), rng.normal(z, 0.008, 6000)]) for z in (0, 2.8, 3.0, 5.8)]
    walls = [np.column_stack([np.zeros(4000), rng.uniform(0, 9, 4000), rng.uniform(a, a + 2.8, 4000)]) for a in (0, 3.0)]
    points, las = np.vstack(layers + walls), laspy.create(point_format=3, file_version="1.4")
    las.x, las.y, las.z = points.T
    las.write(str(tmp_path / "scan.las"))
    code, out, _ = run(capsys, "storeys", tmp_path / "scan.las", "--error", "0.01", "--json")
    floors = [v["z"] for v in json.loads(out)["levels"] if v["kind"] == "floor"]
    assert code == 0 and floors == pytest.approx([0, 3.0], abs=0.03)


def test_models_lists_the_register(capsys):
    code, out, _ = run(capsys, "models")
    assert code == 0 and all(m["name"] in out and m["measured"] in out for m in listed())


@pytest.mark.parametrize("argv", [("flats", ROOT / "README.md"), ("flats", "missing.json"), ("storeys", ROOT / "README.md"), ("storeys", "missing.laz")])
def test_what_cannot_be_read_is_refused_with_a_reason(capsys, argv):
    code, out, err = run(capsys, *argv)
    assert code == 2 and not out and err.startswith("ulpin3d: ")
