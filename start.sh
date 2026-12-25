#!/usr/bin/env bash
exec uvicorn --app-dir src ulpin3d.api.main:app --host 0.0.0.0 --port "${PORT:-8000}"
