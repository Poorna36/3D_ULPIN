# Contributing

1. Read `ai-rules.md`, `AGENT_CONTRACT.md` and the last entries of `progress.md`.
2. Work on a branch. One logical change per commit.
3. For a bug, first add a test to `tests/regression/` that fails because of it.
4. Run `make test lint`.
5. Append what you did, found and verified to `progress.md`.

**Never**
- edit `docs/problem/`: the problem statement and first solution are locked;
- invent a value when data is missing: leave it empty and say why;
- label data REAL without a source and a licence;
- commit secrets, private data or downloads (`data/external/` is ignored by git);
- write a number in a document that no test or experiment produces.
