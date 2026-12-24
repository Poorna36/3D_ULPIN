@echo off
rem run.bat [auto^|normal^|high]     which compute mode to use, see docs/guides/gpu_modes.md
if not "%~1"=="" set ULPIN_COMPUTE=%~1
echo ===================================================
echo Starting Tesseract System (Backend + Frontend)
echo ===================================================

echo [1/2] Starting FastAPI Backend on http://127.0.0.1:8000 ...
start "Tesseract Backend (FastAPI)" cmd /k ".venv\Scripts\python.exe -m uvicorn --app-dir src ulpin3d.api.main:app --host 127.0.0.1 --port 8000"

echo [2/2] Starting React + Vite Frontend on http://127.0.0.1:5173 ...
cd frontend
start "Tesseract Frontend (Vite)" cmd /k "npm run dev -- --host 127.0.0.1 --port 5173"
cd ..

echo.
echo ===================================================
echo Applications are running:
echo   - Frontend:          http://127.0.0.1:5173/
echo   - Backend API Docs:  http://127.0.0.1:8000/docs
echo   - Examiner Console:  http://127.0.0.1:8000/console/
echo ===================================================
