# Changelog

Details of every change are in `progress.md`.

## 2.0.0 (not yet released)

### Methods
- **Decision rule (M1).** Every measured check ends in PASS, FAIL or UNVERIFIABLE and says how large a violation the survey could have proved.
- **Natural key (M2).** Survives new surveys: one stored offset per corner. Versions 1 and 2 are replaced.
- **Rooms to flats (M3).** A small graph network and an optimiser replace the old grouping, which never called its optimiser.
- **Floor count as a range (M4)** and **signed checkpoints of the log (M5).**
- **Buildings in photos** with the FLAIR-HUB models of IGN, together with measured heights.

### GPU modes
- Auto, Normal and High-end, chosen in the *Performance* menu, with `--compute`, `ULPIN_COMPUTE` or `?compute=`. Rules never depend on the mode.

### Server
- **Read-only mode** (`ULPIN_READ_ONLY`), on by default when hosted, because there is no login.

### Fixed
- 37 faults found by an audit of our own code, each with a test. Among them: IDs for shapes that do not exist, checks that passed without running,
  overlaps that were wrong at map coordinates, a repealed law, and rooms invented from IFC files.

### Removed
- Unsourced violations, rights, approvals, examiner sign-offs and "Verified" labels on demonstration buildings.
- Answers that the site made up when the server was unreachable or refused a request.
- The old console at `/console` and a second, unused server application.
- Measurements that no script could repeat.

### Added
- Experiments E1 to E11 with result files; `make reproduce` repeats all of them.
- A page of results, a page of limits and risks, model cards, datasheets, and a draft of the paper. CI compares their numbers with the result files.
- Exports with real geometry: CityJSON 2.0, IFC 4.3, LADM classes.
- Survey evidence for registered objects (`POST /observe/{rid}`).

### Changed
- All Python code is one package, `src/ulpin3d`. `uvicorn backend.api.main:app` still works.
- Data folders are named after how far the data can be trusted.
- Documents that described the plan instead of the code are in `docs/archive/before_audit/`.
