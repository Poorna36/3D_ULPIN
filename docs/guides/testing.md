# Tests

```
make test                                          everything
.venv/bin/python -m pytest tests/regression        one folder
.venv/bin/python -m pytest -k natural_key          by name
cd frontend && npm test                            the site
```

| Folder | What it holds |
|---|---|
| `tests/unit` | One module at a time |
| `tests/integration` | Whole paths through the server: register, check, decide, export |
| `tests/conformance` | IDs and keys: format, uniqueness, same result everywhere, two offices side by side |
| `tests/photogrammetry` | Surveys from photos to buildings, with a stand-in for NodeODM |
| `tests/regression` | One test for every fault the audit found (A1 to A37), and for claims about real buildings that must not come back |
| `frontend/tests` | Graphics and compute modes, first-person walk, IDs in the browser |

**For a bug, write the failing test first**, in `tests/regression/`.

Tests need no network, no graphics card and no large model. `tests/conftest.py` switches the photo model off; `tests/unit/test_compute.py` pretends to be machines with
different cards.

CI (`.github/workflows/ci.yml`) runs all of this for every push, plus three checks of the documents: links lead somewhere, numbers match the result files, and the locked
files are unchanged.

Tests show that the code does what we meant. Whether that is any good is the job of the [experiments](reproduce.md).
