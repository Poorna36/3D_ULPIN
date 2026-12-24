# 3D ULPIN

A research prototype that gives flats, floors, parking levels and tunnels a proposed 3D identifier, and checks what
the available evidence can and cannot prove about them.

> **Not an official ULPIN.** Identifiers from this project are proposals. They are not issued by any authority and
> say nothing about ownership. Demonstration buildings are unverified and carry no rights, approvals or findings.

Built for problem statement SIH26011, *3D ULPIN Generation and Vertical Property Mapping System*.

## Quick start

```bash
./run.sh            # Linux, macOS: API on :8000, site on :5173 (first run installs everything)
./run.sh --odm      # also starts a drone photogrammetry worker (Docker)
run.bat             # Windows, expects .venv and frontend/node_modules
```

Settings are in `.env` and `frontend/.env.local`; see the two `.env.example` files. The globe also runs without a
Cesium ion token, with flat terrain.

```bash
make setup          # Python environment and site packages
make test           # backend and site tests
make lint
```

## Where things are

| Folder | What it holds |
|---|---|
| `src/ulpin3d/identity` | IDs, natural key, spatial address, continuity test, registry |
| `src/ulpin3d/evidence` | Readers, provenance, coordinate systems, measurement error |
| `src/ulpin3d/reconstruction` | Drone photogrammetry, building extraction, floor levels |
| `src/ulpin3d/delineation` | Grouping rooms into flats |
| `src/ulpin3d/validation` | Checks T0 to T4 and the ranking of findings |
| `src/ulpin3d/rights` | Rights model, statutes, exports |
| `src/ulpin3d/simulation` | Synthetic buildings, sensors and defects |
| `src/ulpin3d/api` | HTTP interface and demonstration records |
| `frontend` | Web site (React, CesiumJS, Three.js) |
| `tests` | `unit`, `integration`, `conformance`, `photogrammetry`, and `regression` for every bug found |
| `data` | `reference` (real, licensed), `proxy` (stand-ins), `synthetic`, `metadata` |
| `docs` | `problem` (locked), `specification`, `methods`, `evaluation`, `decisions`, `guides`, `archive` |

The evidence behind the project is on the `research` branch: literature, law, datasets, similar projects and an audit
of this code.

## Rules of the project

- A check that did not run is `UNVERIFIABLE`, never a pass.
- Every record says where it comes from: real, proxy, synthetic or unverified.
- Models propose, rules decide, people sign.
- Geometry from photos or scans is not proof of a legal boundary.

`ai-rules.md` and `AGENT_CONTRACT.md` bind everyone who changes the repository. `progress.md` is the append-only
engineering log. Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before a change.
