# 3D ULPIN

A research prototype that gives flats, floors, parking levels and tunnels a proposed 3D identifier, and tells what the available
evidence can and cannot prove about them.

> **Not an official ULPIN.** Identifiers from this project are proposals. They are not issued by any authority and
> say nothing about ownership. Demonstration buildings are unverified and carry no rights, approvals or findings.

Built for problem statement SIH26011, *3D ULPIN Generation and Vertical Property Mapping System*.

## What is different here

A check usually compares a survey with a limit and answers yes or no. This project asks first **what the survey is able to prove**. A check ends in
PASS, FAIL or UNVERIFIABLE, and says how large a violation would have to be before this evidence could show it.

| Question | Result | Measured on |
|---|---|---|
| How often is a building accused that just keeps the limit? | At most 6.0% of surveys, against up to 100% with fixed limits | Simulated surveys (E3) |
| Does the key of a flat survive a new survey with 5 cm error? | 86.5%. Rounded coordinates: 0.04% | 2,700 real flat outlines, simulated surveys (E2) |
| Can flats be found from the rooms of a plan? | 93.0% exactly right. Best simple rule: 54.3% | 10,066 real Swiss flats (E7) |
| Can floors be counted from outside? | New York: the range holds the truth in 95.8% of cases. **India: only 84.2%** | 117,143 and 374 buildings (E5, E6) |

**Nothing was measured on an Indian building with known truth**, because we found no open data for it. All results: [results.md](docs/evaluation/results.md).
What they do not show: [limitations.md](docs/evaluation/limitations.md).

## Quick start

```bash
./run.sh                          # Linux, macOS: server on :8000, site on :5173 (the first run installs everything)
./run.sh --odm                    # also starts a worker that turns drone photos into 3D (Docker)
./run.sh --odm --compute high     # uses an NVIDIA card; run.ps1 and run.bat do the same on Windows
./run.sh --demo                   # for showing it live, see talk/demo.md
API_PORT=8031 WEB_PORT=5181 ./run.sh       # other ports, for example beside an older copy
```

```bash
make setup                        # Python environment and packages of the site
make test lint                    # has to pass before every commit
make reproduce                    # repeats the experiments and rebuilds every table and figure
```

Settings are in `.env` and `frontend/.env.local`; see the two `.env.example` files. The globe also runs without a Cesium ion token, with flat terrain.

**Normal or High-end GPU:** the *Performance* menu on the site switches between Auto, Normal and High-end. The mode changes speed and the models that make proposals,
never the rules. See [gpu_modes.md](docs/guides/gpu_modes.md).

## How it works

1. **Intake.** Every file gets a source, a licence and a label: real, proxy, synthetic or unverified.
2. **Coordinates.** Map zone, height reference and error are settled before anything is compared.
3. **Expected model** from plans, **observed model** from drone photos, scans or point clouds.
4. **Alignment** with one common offset, then **units**: rooms become flats.
5. **Identity:** a permanent ID, a key computed from the shape, an address made of grid cells, and a random public ID that gives nothing away.
6. **Checks T0 to T4** with a rule that knows the error of the survey.
7. **An examiner** decides everything that is not a clear pass.
8. **Registry** with versions, a hash-chained log and signed checkpoints, and **export** to CityJSON, IFC and LADM classes.

Details: [architecture.md](docs/specification/architecture.md).

## Where things are

| Folder | What it holds |
|---|---|
| `src/ulpin3d` | The Python package: `identity`, `evidence`, `compute`, `reconstruction`, `delineation`, `validation`, `rights`, `simulation`, `api` |
| `frontend` | Web site (React, CesiumJS, Three.js) |
| `experiments`, `results` | One script and one result file for each question E1 to E11 |
| `models` | Small models with their [cards](models/README.md); large ones are downloaded |
| `data` | `reference` (real, licensed), `proxy` (stand-ins), `synthetic`, `metadata` |
| `tests` | `unit`, `integration`, `conformance`, `photogrammetry`, and `regression` for every fault found |
| `docs` | [Index of all documents](docs/README.md) |
| `paper` | Draft of the conference paper |
| [`talk`](talk/README.md) | Slides, live demo and likely questions |
| [`research`](research/README.md) | The evidence behind the project: literature, law, datasets, similar projects and an audit of this code |

## Rules of the project

- A check that did not run is `UNVERIFIABLE`, never a pass.
- Every record says where it comes from: real, proxy, synthetic or unverified.
- Models propose, rules decide, people sign.
- Geometry from photos or scans is not proof of a legal boundary.
- No number in a document without a result file. CI compares them.

`ai-rules.md` and `AGENT_CONTRACT.md` bind everyone who changes the repository. `progress.md` is the append-only
engineering log. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before a change.

## Licence

[Apache-2.0](LICENSE) for our code, models and documentation. The problem statement, the paper, stored papers of others and third-party data
keep their own terms; [NOTICE](NOTICE) lists them.
