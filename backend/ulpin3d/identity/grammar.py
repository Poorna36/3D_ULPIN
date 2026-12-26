"""
Grammar and check character of the prototype 3D identifier (docs/specification/identifiers.md on the branch papers-and-docs).
"""
import re
import secrets
from dataclasses import dataclass
from typing import Set

# Crockford's Base32 alphabet (excludes I, L, O, U to prevent transcription error)
CROCKFORD_BASE32 = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"

# Alphanumeric charset for ISO 7064 MOD 37,36
ISO7064_CHARSET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# Valid 3D ULPIN object classes (docs/specification/identifiers.md on the branch papers-and-docs)
VALID_CLASSES: Set[str] = {
    "S",  # Surface parcel column
    "B",  # Building envelope
    "L",  # Level / storey volume
    "U",  # Unit (apartment / commercial)
    "C",  # Common area (general / limited)
    "P",  # Accessory (parking, storage)
    "A",  # Airspace lot (air-right volume)
    "T",  # Subterranean lot / tunnel
    "E",  # Elevated corridor
    "I",  # Utility-network segment
}


@dataclass(frozen=True)
class RIDComponents:
    """Deconstructed components of a 3D ULPIN Registry Identifier."""
    ulpin14: str
    bld_seq: str
    cls: str
    seq: str
    chk: str
    raw: str

    @property
    def payload(self) -> str:
        return f"{self.ulpin14}{self.bld_seq}{self.cls}{self.seq}"

    @property
    def formatted(self) -> str:
        return f"{self.ulpin14}-{self.bld_seq}-{self.cls}{self.seq}-{self.chk}"

    @property
    def compact(self) -> str:
        return f"{self.payload}{self.chk}"


# ==============================================================================
# 2A. ISO 7064 MOD 37,36 Check Symbol & RID Grammar
# ==============================================================================

def compute_check_symbol(payload: str) -> str:
    """
    Check character by ISO 7064 MOD 37,36.
    Catches every single wrong character, and 99.84% of swaps of two neighbouring characters: 72 of the
    45,360 possible cases go unnoticed (backend/tests/conformance/test_check_symbol.py counts them all).
    """
    clean_payload = "".join(c.upper() for c in payload if c.isalnum())
    if not clean_payload:
        raise ValueError("Payload must contain at least one alphanumeric character.")

    M = 36
    P = 37
    product = M

    for ch in clean_payload:
        idx = ISO7064_CHARSET.find(ch)
        if idx == -1:
            raise ValueError(f"Character '{ch}' not in ISO 7064 charset.")
        sum_ = (product + idx) % M
        if sum_ == 0:
            sum_ = M
        product = (sum_ * 2) % P

    check_value = (M + 1 - (product % M)) % M
    return ISO7064_CHARSET[check_value]


def verify_check_symbol(full_rid_or_payload_with_check: str) -> bool:
    """
    Verifies that the trailing check symbol matches the computed check symbol
    over the preceding payload.
    """
    cleaned = "".join(c.upper() for c in full_rid_or_payload_with_check if c.isalnum())
    if len(cleaned) < 2:
        return False
    payload = cleaned[:-1]
    expected_chk = cleaned[-1]
    try:
        return compute_check_symbol(payload) == expected_chk
    except ValueError:
        return False


def format_rid(ulpin14: str, bld_seq: str, cls: str, seq: str) -> str:
    """
    Formats and validates a canonical 3D ULPIN (RID) string:
    Grammar: ULPIN14-BLD-CLSSEQ-CHK
    """
    clean_ulpin14 = ulpin14.strip().upper()
    if len(clean_ulpin14) != 14 or not clean_ulpin14.isalnum():
        raise ValueError(f"ULPIN14 must be exactly 14 alphanumeric chars, got '{ulpin14}' (len {len(clean_ulpin14)})")

    clean_bld = bld_seq.strip().upper()
    if len(clean_bld) != 5 or not clean_bld.startswith("B"):
        raise ValueError(f"Building sequence must be 'B' + 4 Crockford Base-32 chars, got '{bld_seq}'")
    for ch in clean_bld[1:]:
        if ch not in CROCKFORD_BASE32:
            raise ValueError(f"Character '{ch}' in building sequence '{bld_seq}' not in Crockford Base-32")

    clean_cls = cls.strip().upper()
    if clean_cls not in VALID_CLASSES:
        raise ValueError(f"Invalid 3D property class '{cls}'. Must be one of {sorted(VALID_CLASSES)}")

    clean_seq = seq.strip().upper()
    if len(clean_seq) != 5:
        raise ValueError(f"Unit sequence must be 5 Crockford Base-32 chars, got '{seq}' (len {len(clean_seq)})")
    for ch in clean_seq:
        if ch not in CROCKFORD_BASE32:
            raise ValueError(f"Character '{ch}' in unit sequence '{seq}' not in Crockford Base-32")

    payload = f"{clean_ulpin14}{clean_bld}{clean_cls}{clean_seq}"
    chk = compute_check_symbol(payload)
    return f"{clean_ulpin14}-{clean_bld}-{clean_cls}{clean_seq}-{chk}"


def parse_rid(rid: str) -> RIDComponents:
    """
    Parses and validates a 3D ULPIN (hyphenated or compact), checking integrity.
    """
    cleaned = "".join(c.upper() for c in rid if c.isalnum())
    if len(cleaned) != 26:
        raise ValueError(f"Invalid 3D ULPIN length ({len(cleaned)} chars). Expected 26 alphanumeric chars.")

    ulpin14 = cleaned[0:14]
    bld_seq = cleaned[14:19]
    cls_char = cleaned[19]
    seq = cleaned[20:25]
    chk = cleaned[25]

    if not bld_seq.startswith("B"):
        raise ValueError(f"Building sequence must start with 'B', got '{bld_seq}'")
    if cls_char not in VALID_CLASSES:
        raise ValueError(f"Invalid class character '{cls_char}' in RID.")

    payload = cleaned[:25]
    expected_chk = compute_check_symbol(payload)
    if chk != expected_chk:
        raise ValueError(f"Check symbol mismatch for RID '{rid}'. Expected '{expected_chk}', got '{chk}'.")

    return RIDComponents(
        ulpin14=ulpin14,
        bld_seq=bld_seq,
        cls=cls_char,
        seq=seq,
        chk=chk,
        raw=rid
    )


# ------------------------------------------------------------------ public ID
_PUBLIC_ID = re.compile(rf"[A-Z]{{2}}-[{CROCKFORD_BASE32}]{{10}}-[0-9A-Z]")


def new_public_id(state: str) -> str:
    """A name that may be shown to anybody: the state, ten random characters and a check character.

    The ID contains the number of the parcel, which the Department of Land Resources computes from its coordinates and
    wants kept from the public. Its concept paper suggests a random number with the code of the state instead.
    """
    code = state.upper() if re.fullmatch(r"[A-Za-z]{2}", state or "") else "XX"
    number = "".join(secrets.choice(CROCKFORD_BASE32) for _ in range(10))
    return f"{code}-{number}-{compute_check_symbol(code + number)}"


def is_public_id(text: str) -> bool:
    """Well formed and with the right check character. Says nothing about whether it was ever issued."""
    return bool(_PUBLIC_ID.fullmatch(text)) and compute_check_symbol(text[:-1]) == text[-1]
