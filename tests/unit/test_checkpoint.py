"""M5: a checkpoint kept elsewhere finds what the hash chain alone cannot."""
import json
import sqlite3

import pytest

from ulpin3d.identity.checkpoint import (Checkpoint, check_log, inclusion_proof, main, make_checkpoint, merkle_root, new_key, public_key,
                                         verify_inclusion)
from ulpin3d.identity.registry import GENESIS_HASH, RegistryStore, audit_hash


def test_every_entry_can_be_proven_and_nothing_else():
    for size in range(1, 34):
        log = [f"entry {i}" for i in range(size)]
        root = merkle_root(log)
        for i in range(size):
            proof = inclusion_proof(log, i)
            assert len(proof) <= 6 and verify_inclusion(log[i], i, size, proof, root)
            assert not verify_inclusion("forged", i, size, proof, root)
            assert not verify_inclusion(log[i], i, size, proof[:-1], root) or size == 1
            if size > 1:
                assert not verify_inclusion(log[i], (i + 1) % size, size, proof, root)


def rewrite(path, log_id, payload):
    """What an administrator with full access can do: change an old entry and rebuild all later hashes."""
    with sqlite3.connect(path) as db:
        db.execute("UPDATE audit_log SET payload_json = ? WHERE log_id = ?", (payload, log_id))
        prev = GENESIS_HASH
        for row in db.execute("SELECT log_id, rid, action, actor, finding_id, payload_json, created_at FROM audit_log ORDER BY log_id").fetchall():
            this = audit_hash(prev, *row[1:])
            db.execute("UPDATE audit_log SET prev_hash = ?, this_hash = ? WHERE log_id = ?", (prev, this, row[0]))
            prev = this


@pytest.fixture
def registry(tmp_path):
    store = RegistryStore(str(tmp_path / "r.db"))
    for i in range(5):
        store.append_audit_log("B1", "EXAMINER_REJECT", "examiner", {"note": f"case {i}"})
    return store


def test_an_insider_rewrite_passes_the_chain_but_not_the_checkpoint(registry):
    key = new_key()
    checkpoint = make_checkpoint(registry.audit_hashes(), key)
    registry.append_audit_log("B1", "ALLOCATE", "node", {})
    assert check_log(registry.audit_hashes(), checkpoint, public_key(key)) | {"reason": ""} == {"valid": True, "reason": "", "entries_since": 1}

    rewrite(registry.db_path, 2, json.dumps({"note": "accepted after all"}))
    assert registry.verify_audit_chain()["valid"]                      # the chain is consistent again
    result = check_log(registry.audit_hashes(), checkpoint, public_key(key))
    assert not result["valid"] and "first 5 entries were changed" in result["reason"]


def test_a_shortened_log_and_a_foreign_signature_are_refused(registry):
    key = new_key()
    entries = registry.audit_hashes()
    checkpoint = make_checkpoint(entries, key)
    assert not check_log(entries[:-1], checkpoint, public_key(key))["valid"]
    assert not check_log(entries, make_checkpoint(entries, new_key()), public_key(key))["valid"]
    forged = Checkpoint(**{**checkpoint.to_dict(), "size": 3, "root": merkle_root(entries[:3])})
    assert not check_log(entries, forged, public_key(key))["valid"]


def test_command_line(registry, tmp_path, capsys):
    key, saved = tmp_path / "key", tmp_path / "checkpoint.json"
    assert main(["key", str(key)]) == 0
    trusted = capsys.readouterr().out.strip()
    assert key.stat().st_mode & 0o077 == 0
    assert main(["make", "--db", registry.db_path, "--key", str(key)]) == 0
    saved.write_text(capsys.readouterr().out)
    assert main(["check", str(saved), "--db", registry.db_path, "--trusted-key", trusted]) == 0
    rewrite(registry.db_path, 1, "{}")
    assert main(["check", str(saved), "--db", registry.db_path, "--trusted-key", trusted]) == 1
