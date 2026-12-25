"""
Conformance Test Suite for ISO 7064 MOD 37,36 and RID Grammar
"""
import pytest
from ulpin3d.identity.grammar import (
    compute_check_symbol,
    verify_check_symbol,
    format_rid,
    parse_rid,
    ISO7064_CHARSET,
    is_public_id
)


def test_format_and_parse_valid_rid():
    rid = format_rid(
        ulpin14="SYNTHETIC0001A",
        bld_seq="B0004",
        cls="U",
        seq="0A3F1"
    )
    assert len(rid) == 29  # 14 + 1 + 5 + 1 + 6 + 1 + 1 = 29 chars with hyphens
    parsed = parse_rid(rid)
    assert parsed.ulpin14 == "SYNTHETIC0001A"
    assert parsed.bld_seq == "B0004"
    assert parsed.cls == "U"
    assert parsed.seq == "0A3F1"
    assert verify_check_symbol(rid) is True


PAYLOAD = "SYNTHETIC0001AB0004U0A3F1"


def test_every_wrong_character_is_noticed():
    """All 35 wrong characters at all 25 places."""
    chk = compute_check_symbol(PAYLOAD)
    for pos, right in enumerate(PAYLOAD):
        for wrong in ISO7064_CHARSET.replace(right, ""):
            assert not verify_check_symbol(PAYLOAD[:pos] + wrong + PAYLOAD[pos + 1:] + chk)


def test_a_few_swapped_neighbours_go_unnoticed():
    """The standard does not promise to find every swap, and neither may we. Counted completely: 72 of 45,360."""
    unnoticed = 0
    for a in ISO7064_CHARSET:
        for b in ISO7064_CHARSET:
            if a != b:
                unnoticed += compute_check_symbol(a + b) == compute_check_symbol(b + a)
    assert unnoticed == 2      # two pairs from the start state, for example; all states are counted in conformance.py


def test_invalid_classes_rejected():
    with pytest.raises(ValueError):
        format_rid("SYNTHETIC0001A", "B0001", "Z", "00001")  # 'Z' is invalid class


def test_invalid_length_rejected():
    with pytest.raises(ValueError):
        format_rid("SHORT", "B0001", "U", "00001")  # ULPIN14 must be 14 chars


def test_example_ids_in_the_documents_are_valid():
    """The specification once showed an ID with a wrong check character."""
    import pathlib
    import re
    root = pathlib.Path(__file__).resolve().parents[2]
    pattern = re.compile(r"\b[A-Z0-9][A-Z0-9-]{12}[A-Z0-9]-B[0-9A-Z]{4}-[SBLUCPATEI][0-9A-Z]{5}-[0-9A-Z]\b")
    files = [root / "README.md", *(p for p in (root / "docs").rglob("*.md") if not {"archive", "problem"} & set(p.parts))]
    found = {rid for p in files for rid in pattern.findall(p.read_text(encoding="utf-8"))}
    assert found and [rid for rid in found if not verify_check_symbol(rid)] == []
    public = {i for p in files for i in re.findall(r"\b[A-Z]{2}-[0-9A-Z]{10}-[0-9A-Z]\b", p.read_text(encoding="utf-8"))}
    assert public and [i for i in public if not is_public_id(i)] == []
