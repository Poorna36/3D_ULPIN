# Backend

The Python package `ulpin3d` and everything it needs.

| Folder | Content |
|---|---|
| [`ulpin3d/api`](ulpin3d/api) | Server (FastAPI) and the demonstration records |
| [`ulpin3d/identity`](ulpin3d/identity) | Identifiers, natural key, registry, hash-chained log, signed checkpoints |
| [`ulpin3d/evidence`](ulpin3d/evidence) | Readers for plans, maps and scans; where every record comes from |
| [`ulpin3d/reconstruction`](ulpin3d/reconstruction) | Buildings and floor levels from [drone photos](ulpin3d/reconstruction/photogrammetry/README.md) and point clouds |
| [`ulpin3d/delineation`](ulpin3d/delineation) | Rooms of a plan to flats |
| [`ulpin3d/validation`](ulpin3d/validation), [`ulpin3d/rights`](ulpin3d/rights) | The checks with three answers; rights and the statute register |
| [`ulpin3d/compute`](ulpin3d/compute) | Normal and high-end mode, running the models from [`ml/models`](../ml/models/README.md) |
| [`ulpin3d/simulation`](ulpin3d/simulation) | Invented buildings with known errors, for tests and experiments |
| [`data`](data) | `reference` is real, with source and licence; `proxy` stands in for real data; `synthetic` is generated |
| [`tests`](tests) | Unit, integration, conformance and regression tests |
| [`scripts`](scripts) | Tools that are run by hand |
| [`api/main.py`](api/main.py) | Only forwards to the server, for hosting that still starts `backend.api.main:app` |

Run these in the main folder of the repository, where `pyproject.toml` and `requirements.txt` cover `backend/` and `ml/` together:

```bash
make setup          # once
make test-backend
.venv/bin/python -m uvicorn --app-dir backend ulpin3d.api.main:app --port 8000
```

All requests and settings: [api.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/specification/api.md), [configuration.md](https://github.com/piyushshukla11/3D_ULPIN/blob/papers-and-docs/docs/specification/configuration.md).
