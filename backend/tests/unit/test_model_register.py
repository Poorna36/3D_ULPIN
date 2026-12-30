"""The register of models tells the truth: files are the ones that were measured, every model has a card, and every number comes from a result."""
import re

from fastapi.testclient import TestClient

from ulpin3d.api.main import app
from ulpin3d.compute import register
from ulpin3d.compute.modes import MODES
from ulpin3d.paths import MODELS

CARDS = [re.split(r"[:/ ]", line[3:])[0] for line in (MODELS / "README.md").read_text(encoding="utf-8").splitlines() if line.startswith("## ")]


def test_every_model_has_a_card_a_licence_a_result_and_a_word_on_india():
    seen = register.entries()
    assert len({m["id"] for m in seen}) == len(seen) >= 5
    assert {m["card"] for m in seen} == set(CARDS)
    for m in register.listed():
        assert all(m[k] for k in ("task", "kind", "used_in", "licence", "trained_on")), m["id"]
        assert re.search(r"\d+\.\d%", m["measured"]) and "{" not in m["measured"] + m["india"], m["id"]
        assert m["india"], f"{m['id']}: say what is known about India, or that nothing is"


def test_the_files_are_the_ones_that_were_measured():
    for m in register.entries():
        if "files" in m:
            assert register.damaged(m) == [], m["id"]
    ours = {str(p.relative_to(MODELS).as_posix()) for p in MODELS.glob("*/*.onnx") if p.parent.name != "photo"}
    assert ours - {name for m in register.entries() for name in m.get("files", {})} == {"units/network_plain.onnx"}   # a baseline, not used


def test_a_changed_or_missing_file_is_noticed(tmp_path, monkeypatch):
    m = next(m for m in register.entries() if m["id"] == "floors")
    monkeypatch.setattr(register, "MODELS", tmp_path)
    assert len(register.damaged(m)) == 2
    (tmp_path / "floors").mkdir()
    (tmp_path / "floors" / "floors.onnx").write_bytes(b"something else")
    assert "floors/floors.onnx" in register.damaged(m)


def test_every_mode_uses_a_photo_model_of_the_register():
    assert {m.photo_model for m in MODES.values()} == {m["download"] for m in register.entries() if "download" in m}


def test_the_server_lists_the_models():
    answer = TestClient(app).get("/api/models").json()
    assert [m["id"] for m in answer["models"]] == [m["id"] for m in register.entries()]
    assert "proposal" in answer["note"] and all(m["installed"] or m["to_install"] for m in answer["models"])
