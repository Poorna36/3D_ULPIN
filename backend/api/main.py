"""Forwards to ulpin3d.api.main so that `uvicorn backend.api.main:app` keeps working.

Hosting dashboards may still use that command. New set-ups should run
`uvicorn --app-dir src ulpin3d.api.main:app`.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "src"))

from ulpin3d.api.main import app  # noqa: E402,F401
