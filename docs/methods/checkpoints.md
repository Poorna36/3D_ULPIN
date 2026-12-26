# M5: checkpoints for the log

Code: `backend/ulpin3d/identity/checkpoint.py`.

Every log entry holds the hash of the one before, so careless changes are found. That does not stop an administrator: they can change an old entry and rebuild
every later hash. We tried it, and the check of the chain still says "valid".

A checkpoint ends this. It is a short signed statement, "at this time the log had *n* entries with this Merkle root", kept where the administrator of the
database cannot write: with another authority, in a public repository or on paper. Later anyone can show that the old entries are still the same, or that one entry
was in the log, without seeing the others.

```
ulpin3d-checkpoint key signing.key                       once; prints the public key
ulpin3d-checkpoint make --key signing.key > 2026-12-25.json   regularly; store the file elsewhere
ulpin3d-checkpoint check 2026-12-25.json --trusted-key …      any time later
```

The construction follows Certificate Transparency (RFC 6962) and Crosby and Wallach (2009). It is not new. It protects only what happened before the last
checkpoint, and only if the signing key and the checkpoints are not kept with the database.
