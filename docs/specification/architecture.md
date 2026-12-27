# How the parts work together

The system gives flats, floors, parking levels and tunnels a proposed 3D identifier, and tells what the available evidence can and cannot prove about
them. It does not decide who owns what, and its IDs are not official.

## Five rules

1. **No silent pass.** A check that did not run, or had nothing to work with, says `UNVERIFIABLE` and names what is missing.
2. **No number without an error.** A measurement whose error is unknown can never end in a pass.
3. **Datum before geometry.** Heights are compared only when both sides say what they refer to, or when the difference cancels.
4. **Models propose, rules decide, people sign.** No model output reaches a verdict or the registry on its own.
5. **No claim without a result file.** `docs/claims.yaml` and `ml/claims.yaml` tie the numbers in the documents to `ml/results/`; CI fails when they differ.

## Workflow

```mermaid
flowchart LR
  A["1 Intake<br/>source, licence, label"] --> B["2 Coordinates<br/>zone, height reference, error"]
  B --> C["3 Expected model<br/>plans, IFC"]
  B --> D["4 Observed model<br/>drone, LiDAR, scans"]
  C --> E["5 Align<br/>one offset for the building"]
  D --> E
  E --> F["6 Units<br/>rooms to flats (M3)"]
  F --> G["7 Identity<br/>ID, natural key (M2), address"]
  G --> H["8 Checks T0 to T4<br/>decision rule (M1)"]
  H --> I["9 Examiner<br/>decides what is not a pass"]
  I --> J["10 Registry<br/>versions, log, checkpoints (M5)"]
  J --> K["11 Export<br/>CityJSON, IFC, LADM classes"]
```

The compute mode (Normal or High-end) can only influence stage 4.

| Stage | What happens | Module | What stops or marks a record |
|---|---|---|---|
| 1 Intake | Every file gets a source, licence and label: real, proxy, synthetic, unverified | `evidence/provenance.py` | An unknown label fails T0 |
| 2 Coordinates | UTM zone from the position; old Indian maps with their 22 m conversion error; height reference recorded | `identity/placement.py`, `evidence/datum_transform.py` | No position: comparisons only inside the building |
| 3 Expected model | DXF, IFC and JSON plans become solids. Nothing is filled in | `evidence/plan_parser.py`, `ifc_reader.py`, `plan_to_levels.py` | Missing units or shapes: the file is refused |
| 4 Observed model | Drone photos become surfaces, surfaces become buildings; a scan of the inside becomes storeys | `reconstruction/` | What the photo model does not recognise is marked as disputed |
| 5 Align | Planned and observed levels are matched; a common offset is estimated once | `validation/t3_reconciliation.py` | An offset of more than half a storey cannot be told from a missing floor |
| 6 Units | The plan's own flats, or a proposal with a measured confidence | `delineation/` | A proposal of a model is refused until a person approves it by name |
| 7 Identity | Permanent ID, natural key, grid address, continuity test | `identity/` | Open shapes, duplicates and unclear continuity are refused |
| 8 Checks | T0 to T4 on every object | `validation/` | Anything but PASS goes to stage 9 |
| 9 Examiner | Findings in a suggested order; accept, reject or override with a reason; logged | `validation/triage.py`, `api/main.py`, site | An override needs a justification |
| 10 Registry | One transaction per registration; versions and log are hash-chained; signed checkpoints are kept elsewhere | `identity/registry.py`, `checkpoint.py` | A broken chain fails T0 |
| 11 Export | Same IDs and shapes in every format; the natural key can be recomputed from the file | `rights/export.py` | A record without an outline is not exported |

## Code

On the main branch, next to `frontend/` and `ml/`:

```
backend/ulpin3d/
  identity/        IDs, natural key, address, continuity, registry, checkpoints
  evidence/        readers, source labels, coordinate systems, measurement errors
  compute/         GPU modes, hardware detection, model loading
  reconstruction/  drone photogrammetry, buildings, floor levels and counts
  delineation/     rooms to flats
  validation/      decision rule, T0 to T4, ranking of findings
  rights/          rights, statutes, exports
  simulation/      buildings, surveys and defects with known truth
  api/             HTTP interface, demonstration records
  solids.py        exact overlaps, outlines and self-crossings
```

The server is one Python process with SQLite. The site is a React application with CesiumJS for the globe and Three.js for the inside of buildings.
