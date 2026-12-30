# Working on the code

## Set up

```
git clone https://github.com/Poorna36/3D_ULPIN && cd 3D_ULPIN
make setup        Python environment in .venv, packages of the site
make test lint    has to pass before every commit
make help         everything else
make container    website and server in Docker, on :8000
make run          server on :8000, site on :5173
```

Python 3.11 or newer; Node 20.19, 22.12 or newer. Docker only for drone photogrammetry and the outside validators of E10.

## Two branches

| Branch | Holds |
|---|---|
| `pro1`, the main branch | `backend/`, `frontend/` and `ml/`, with a README in each. No other documents |
| `papers-and-docs`, this one | The paper, the talk, the research, all longer documents, the rules and the log |

To change both, put them side by side in the folder of this branch:

```
git clone -b papers-and-docs https://github.com/Poorna36/3D_ULPIN 3D_ULPIN-papers && cd 3D_ULPIN-papers
make code         the main branch in code/, installed
make check        numbers, links, IDs and locked files; has to pass before every commit here
```

## Before a change

Read `ai-rules.md`, `AGENT_CONTRACT.md` and the last entries of `progress.md`, all on this branch. The files in `docs/problem/` are locked; CI compares their hashes.

## Where things go

| You add | Put it in | And also |
|---|---|---|
| A rule for buildings | `backend/ulpin3d/validation/t0…t4` | Use `decision.py` for anything measured. Limits go into `backend/data/reference/policy.yaml` with a reason |
| A law | `backend/data/reference/statutes.yaml` | Source, date, and how much of it was read |
| A model | `ml/models/`, with a card in `ml/models/README.md` | Training script in `ml/experiments/`, hash check when it is downloaded |
| A number in a document | `docs/claims.yaml`; for the README and the model cards `ml/claims.yaml` | A result file that holds it |
| Data | `backend/data/reference`, `proxy` or `synthetic` | Source, licence and label. Large files are fetched into `ml/data/` |
| A block of the campus | `backend/data/reference/dsce_blocks.yaml`: number on the map, name, floors | `python backend/scripts/campus_records.py` |
| Real rooms of a building | `frontend/src/data/knownRooms.js`, with the kind and the source | The views stop calling a building invented once every floor is there |
| A new version of an ID or key | `identity/` | Old ones must stay readable |

Rules must not import `ulpin3d.compute`: a verdict may not depend on the machine. A test checks it.

## Commits

One logical change each, with a message that says what is different now. Add what you did, found and verified to `progress.md`; it is only ever appended to.
