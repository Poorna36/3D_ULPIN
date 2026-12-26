# Tests

```
make test                                          everything
.venv/bin/python -m pytest backend/tests/regression        one folder
.venv/bin/python -m pytest -k natural_key          by name
cd frontend && npm test                            the site
```

| Folder | What it holds |
|---|---|
| `backend/tests/unit` | One module at a time |
| `backend/tests/integration` | Whole paths through the server: register, check, decide, export |
| `backend/tests/conformance` | IDs and keys: format, uniqueness, same result everywhere, two offices side by side |
| `backend/tests/photogrammetry` | Surveys from photos to buildings, with a stand-in for NodeODM |
| `backend/tests/regression` | One test for every fault the audit found (A1 to A37), and for claims about real buildings that must not come back |
| `frontend/tests` | Graphics and compute modes, first-person walk, IDs in the browser |

**For a bug, write the failing test first**, in `backend/tests/regression/`.

Tests need no network, no graphics card and no large model. `backend/tests/conftest.py` switches the photo model off; `backend/tests/unit/test_compute.py` pretends to be machines with
different cards.

CI (`.github/workflows/ci.yml`) runs all of this for every push to the main branch and every pull request, and checks the links and numbers of the README and the model cards.
This branch has a check of its own, `make check`: links lead somewhere, numbers match the result files, example IDs are valid, and the locked files are unchanged.

Tests show that the code does what we meant. Whether that is any good is the job of the [experiments](reproduce.md).
