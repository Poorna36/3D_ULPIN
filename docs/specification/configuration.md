# Settings and limits

## Environment

| Variable | Default | Meaning |
|---|---|---|
| `ULPIN_COMPUTE` | `auto` | `auto`, `normal` or `high`, see [gpu_modes.md](../guides/gpu_modes.md) |
| `ULPIN_PHOTO_MODEL` | on | `off` finds buildings by their heights only |
| `ULPIN_THREADS` | all cores | Threads for the models |
| `REGISTRY_DB_PATH`, `RRR_DB_PATH` | `registry.db`, `rrr.db` | Databases |
| `CORS_ORIGINS` | `*` | Sites that may call the server. Set this in production |
| `NODEODM_URL`, `NODEODM_TOKEN` | `http://localhost:3000` | Photogrammetry worker |
| `ULPIN_RUNS_DIR` | `runs` | Folder of survey jobs |
| `ULPIN_MAX_PHOTOS`, `ULPIN_MAX_PHOTO_MB`, `ULPIN_MAX_ACTIVE_JOBS`, `ULPIN_MIN_FREE_DISK_GB` | 2000, 80, 3, 5 | Guards for shared servers |
| `ULPIN_ROOT` | repository | Where `data/` and `models/` are |

Site: `frontend/.env.local`, see `frontend/.env.example`.

## Limits of the checks

They are in `data/reference/policy.yaml`, each with its reason and marked `law` or `project`. Only one has a legal source, the 3% for the carpet area,
and we know it from secondary sources only. **An authority would have to set the others.**

| Limit | Value | Basis |
|---|---|---|
| Overlap of two ownership volumes | 0 | project |
| Change of a storey's height | 15 cm | project |
| Height of the whole building | 30 cm | project |
| Wall outside the planned outline | 10 cm | project |
| Carpet area against the approved one | 3% | model sale agreement (Maharashtra) |

Setbacks differ between plots, so the required distance is always an input.
