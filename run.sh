#!/usr/bin/env bash
# Start Tesseract locally (Linux / macOS): API on :8000, frontend on :5173.
#   ./run.sh            backend + frontend
#   ./run.sh --odm      also start a CPU NodeODM worker (Docker) for photogrammetry
#   ./run.sh --odm-gpu  same with the NVIDIA GPU worker
#   ./run.sh --compute auto|normal|high   which mode to use (default auto); with
#                       --odm, high starts the NVIDIA worker
# First run creates .venv and installs dependencies.
set -euo pipefail
cd "$(dirname "$0")"

ODM=""
while [ $# -gt 0 ]; do
  case "$1" in
    --odm) ODM="${ODM:-nodeodm}" ;;
    --odm-gpu) ODM=nodeodm-gpu ;;
    --compute) shift; export ULPIN_COMPUTE="${1:-}" ;;
    --compute=*) export ULPIN_COMPUTE="${1#*=}" ;;
    -h|--help) sed -n '2,8p' "$0"; exit 0 ;;
    *) echo "unknown option: $1" >&2; exit 2 ;;
  esac
  shift
done
case "${ULPIN_COMPUTE:-auto}" in
  auto|normal) ;;
  high) if [ "$ODM" = nodeodm ]; then
          if command -v nvidia-smi >/dev/null; then ODM=nodeodm-gpu; else echo "No NVIDIA card found: photogrammetry runs on the processor." >&2; fi
        fi ;;
  *) echo "--compute must be auto, normal or high" >&2; exit 2 ;;
esac
if [ "$ODM" = nodeodm-gpu ]; then export NODEODM_GPU=1; fi

if [ ! -x .venv/bin/python ]; then
  echo "[setup] creating .venv"
  python3 -m venv .venv
  .venv/bin/pip install -q -r requirements.txt
fi
if [ ! -d frontend/node_modules ]; then
  echo "[setup] installing frontend dependencies"
  (cd frontend && npm install --no-audit --no-fund)
fi

if [ -n "$ODM" ]; then
  if [ "$ODM" = nodeodm-gpu ]; then docker compose --profile gpu up -d nodeodm-gpu; else docker compose up -d nodeodm; fi
fi

# Large photo uploads are spooled to TMPDIR; keep them off a RAM-backed /tmp.
mkdir -p runs/.tmp
export TMPDIR="${TMPDIR:-$PWD/runs/.tmp}"

.venv/bin/python -m uvicorn --app-dir src ulpin3d.api.main:app --host 127.0.0.1 --port 8000 &
API_PID=$!
(cd frontend && npm run dev -- --host 127.0.0.1 --port 5173) &
WEB_PID=$!
trap 'kill $API_PID $WEB_PID 2>/dev/null' EXIT INT TERM

cat <<EOF

  Frontend   http://127.0.0.1:5173/
  API docs   http://127.0.0.1:8000/docs
  Console    http://127.0.0.1:8000/console/
  Ctrl+C stops both.
EOF
wait
