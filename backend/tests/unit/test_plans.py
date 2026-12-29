"""The one place for rooms nobody invented: what is let in, what is refused, and what the site is given."""
import json
import pathlib

import pytest
import yaml

from ulpin3d.api.demo import plans

ROOT = pathlib.Path(__file__).resolve().parents[3]
SITE = ROOT / "frontend" / "src" / "mock" / "known_rooms.js"
GOOD = {"kind": "plan", "source": "Fire-exit plan on the wall, photographed on 2 January 2027",
        "levels": {0: [{"x": 0.4, "z": 0.4, "w": 8.0, "d": 5.0, "label": "Classroom A", "type": "classroom"}]}}


def test_the_file_explains_itself_and_starts_empty_of_hand_written_plans():
    written = yaml.safe_load(plans.LIST.read_text(encoding="utf-8"))
    assert "plans" in written and (written["plans"] or {}) == plans.entered()
    text = plans.LIST.read_text(encoding="utf-8")
    assert "not a survey" in text and "x runs along the long side" in text


def test_a_plan_is_let_in_when_it_says_where_it_comes_from():
    kept = plans._checked("DSC-BLD-00026", {**GOOD})
    assert kept["levels"] == {0: GOOD["levels"][0]} and kept["source"] == GOOD["source"]
    assert plans._checked("X", {**GOOD, "kind": "measured"})["kind"] == "measured"
    assert plans._checked("X", {**GOOD, "levels": {"-2": GOOD["levels"][0]}})["levels"].keys() == {-2}


@pytest.mark.parametrize("broken, says", [
    ({"kind": "guess"}, "a plan is plan or measured"),
    ({"source": ""}, "say where the plan comes from"),
    ({"levels": {}}, "a plan with no level"),
    ({"levels": {0: [{"x": 0, "z": 0, "w": 3, "label": "No depth", "type": "office"}]}}, "no d"),
    ({"levels": {0: [{"x": 0, "z": 0, "w": 3, "d": 0, "label": "Flat", "type": "office"}]}}, "a room with no size"),
])
def test_a_plan_that_would_have_to_be_guessed_is_refused(broken, says):
    with pytest.raises(ValueError, match=says):
        plans._checked("DSC-BLD-00026", {**GOOD, **broken})


def test_what_is_written_down_beats_what_was_read_from_the_map(monkeypatch):
    station = next(iter(plans.known()))
    monkeypatch.setattr(plans, "entered", lambda: {station: {**GOOD, "source": "Measured by hand"}})
    assert plans.known()[station]["source"] == "Measured by hand"
    assert station in plans.buildings()


def test_a_building_without_a_plan_says_so_rather_than_inventing_one():
    with pytest.raises(LookupError, match="would be invented"):
        plans.of("DSC-BLD-00026")
    assert all(plans.of(b)["levels"] for b in plans.buildings())


def test_the_site_is_given_exactly_what_the_server_has():
    text = SITE.read_text(encoding="utf-8")
    site = json.loads(text.split("const knownRooms = ")[1].split(";\n\nexport default")[0])
    assert site == json.loads(json.dumps(plans.known())), "run python backend/scripts/campus_records.py"
    assert "do not edit" in text
