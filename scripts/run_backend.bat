@echo off
echo ========================================
echo   Neron - Starting Backend Server
echo ========================================
echo.

cd /d "%~dp0.."

rem Check if virtual environment exists
if not exist "venv\" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
)

rem Activate virtual environment
call venv\Scripts\activate.bat

rem Install dependencies
echo [INFO] Installing dependencies...
pip install -r requirements.txt > nul 2>&1

rem Copy .env.example to .env if not exists
if not exist ".env" (
    echo [INFO] Creating .env from .env.example...
    copy .env.example .env > nul
    echo [WARN] Edit .env to add your API keys!
)

rem Start the server
echo.
echo [INFO] Starting FastAPI server...
echo [INFO] API docs: http://localhost:8000/docs
echo [INFO] Press Ctrl+C to stop
echo.
uvicorn backend.app:app --host 0.0.0.0 --port 8000 --reload

pause
