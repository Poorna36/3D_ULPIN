# Changelog

Details of every change are in `progress.md`.

## Unreleased (branch `backtobasics`)

### Removed
- Unsourced violations, rights, approvals and examiner sign-offs on demonstration buildings.
- Answers that the site made up when the server was unreachable or refused a request.

### Added
- Building export with real geometry (`GET /api/buildings/{id}/export`).
- Tests that run on a clean checkout, continuous integration, `pyproject.toml`.

### Changed
- All Python code is one package, `src/ulpin3d`. `uvicorn backend.api.main:app` still works.
- Data folders are named after how far the data can be trusted.
