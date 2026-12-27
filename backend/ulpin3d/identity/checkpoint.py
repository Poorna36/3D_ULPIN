"""M5: signed checkpoints of the log, kept outside the database.

The hash chain in the registry finds careless changes. It cannot stop someone with full access to the database, who can
change an old entry and rebuild every hash after it: the chain is consistent again. A checkpoint ends that. It is a
short signed statement, "at this time the log had n entries with this Merkle root", stored somewhere the database
administrator cannot write: with another authority, in a public repository, or on paper.

With an old checkpoint anyone can prove
* that the log of today still contains the old one unchanged (consistency), and
* that one entry was in the log at that time, from a few hashes (inclusion), without seeing any other entry.

The construction follows RFC 6962 (Certificate Transparency); Crosby and Wallach (2009) describe the idea. Signatures
are Ed25519. Nothing here is new; it closes a gap the project's own audit found.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from typing import Any, Dict, List, Sequence

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey


def _leaf(entry: str) -> bytes:
    return hashlib.sha256(b"\x00" + entry.encode()).digest()


def _join(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def _half(n: int) -> int:
    """Largest power of two below n."""
    return 1 << (n - 1).bit_length() - 1


def _root(leaves: Sequence[bytes]) -> bytes:
    if not leaves:
        return hashlib.sha256(b"").digest()
    if len(leaves) == 1:
        return leaves[0]
    k = _half(len(leaves))
    return _join(_root(leaves[:k]), _root(leaves[k:]))


def merkle_root(entries: Sequence[str]) -> str:
    return _root([_leaf(e) for e in entries]).hex()


def inclusion_proof(entries: Sequence[str], index: int) -> List[str]:
    """Hashes needed to show that entry `index` is in the log."""
    def way(leaves: Sequence[bytes], i: int) -> List[bytes]:
        if len(leaves) == 1:
            return []
        k = _half(len(leaves))
        return way(leaves[:k], i) + [_root(leaves[k:])] if i < k else way(leaves[k:], i - k) + [_root(leaves[:k])]
    if not 0 <= index < len(entries):
        raise IndexError("the log has no such entry")
    return [h.hex() for h in way([_leaf(e) for e in entries], index)]


def verify_inclusion(entry: str, index: int, size: int, proof: Sequence[str], root: str) -> bool:
    if not 0 <= index < size:
        return False
    node, last, here = _leaf(entry), size - 1, index
    for item in proof:
        if last == 0:
            return False
        other = bytes.fromhex(item)
        if here & 1 or here == last:
            node = _join(other, node)
            while not here & 1 and here:
                here, last = here >> 1, last >> 1
        else:
            node = _join(node, other)
        here, last = here >> 1, last >> 1
    return last == 0 and node.hex() == root


@dataclass(frozen=True)
class Checkpoint:
    size: int
    root: str
    time: str
    signer: str              # public key, hexadecimal
    signature: str = ""

    def _statement(self) -> bytes:
        return json.dumps({"log": "ulpin3d-audit-log", "root": self.root, "size": self.size, "time": self.time}, sort_keys=True).encode()

    def signed_by(self, trusted_key: str) -> bool:
        if self.signer != trusted_key:
            return False
        try:
            Ed25519PublicKey.from_public_bytes(bytes.fromhex(trusted_key)).verify(bytes.fromhex(self.signature), self._statement())
            return True
        except (InvalidSignature, ValueError):
            return False

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


def new_key() -> Ed25519PrivateKey:
    return Ed25519PrivateKey.generate()


def public_key(key: Ed25519PrivateKey) -> str:
    return key.public_key().public_bytes_raw().hex()


def make_checkpoint(entries: Sequence[str], key: Ed25519PrivateKey) -> Checkpoint:
    """Signed statement about the log as it is now. `entries` are the hashes of its entries in order."""
    blank = Checkpoint(len(entries), merkle_root(entries), datetime.now(timezone.utc).isoformat(timespec="seconds"), public_key(key))
    return Checkpoint(**{**blank.to_dict(), "signature": key.sign(blank._statement()).hex()})


def check_log(entries: Sequence[str], checkpoint: Checkpoint, trusted_key: str) -> Dict[str, Any]:
    """Does the log of today still contain the log of the checkpoint?"""
    if not checkpoint.signed_by(trusted_key):
        return {"valid": False, "reason": "The checkpoint is not signed by the trusted key."}
    if len(entries) < checkpoint.size:
        return {"valid": False, "reason": f"The log had {checkpoint.size} entries at {checkpoint.time} and has {len(entries)} now."}
    if merkle_root(entries[:checkpoint.size]) != checkpoint.root:
        return {"valid": False, "reason": f"The first {checkpoint.size} entries were changed after {checkpoint.time}."}
    return {"valid": True, "reason": f"The first {checkpoint.size} entries are the ones signed at {checkpoint.time}.",
            "entries_since": len(entries) - checkpoint.size}


def main(argv: Sequence[str] | None = None) -> int:
    """Command line: `ulpin3d-checkpoint key|make|check`."""
    import argparse
    import os
    import sys

    from ulpin3d.identity.registry import RegistryStore
    p = argparse.ArgumentParser(prog="ulpin3d-checkpoint", description="Signed checkpoints of the registry log")
    sub = p.add_subparsers(dest="command", required=True)
    k = sub.add_parser("key", help="create a signing key; print the public key")
    k.add_argument("key_file")
    m = sub.add_parser("make", help="sign the current state of the log; print the checkpoint")
    c = sub.add_parser("check", help="compare the log with an earlier checkpoint")
    for command in (m, c):
        command.add_argument("--db", default=os.environ.get("REGISTRY_DB_PATH", "registry.db"))
    m.add_argument("--key", required=True, help="file made by the key command")
    c.add_argument("checkpoint", help="file with an earlier checkpoint")
    c.add_argument("--trusted-key", required=True, help="public key of the signer, obtained separately")
    a = p.parse_args(argv)
    if a.command == "key":
        key = new_key()
        with os.fdopen(os.open(a.key_file, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as f:
            f.write(key.private_bytes_raw().hex())
        print(public_key(key))
        return 0
    if not os.path.exists(a.db):
        print(f"no registry at {a.db}", file=sys.stderr)
        return 2
    entries = RegistryStore(a.db).audit_hashes()
    if a.command == "make":
        with open(a.key, encoding="utf-8") as f:
            print(json.dumps(make_checkpoint(entries, Ed25519PrivateKey.from_private_bytes(bytes.fromhex(f.read().strip()))).to_dict(), indent=1))
        return 0
    with open(a.checkpoint, encoding="utf-8") as f:
        result = check_log(entries, Checkpoint(**json.load(f)), a.trusted_key)
    print(result["reason"])
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
