@echo off
echo ========================================
echo   Neron - Starting Frontend Server
echo ========================================
echo.

cd /d "%~dp0..\frontend"

echo [INFO] Installing dependencies if needed...
if not exist "node_modules" (
    call npm install
)

echo [INFO] Starting Vite dev server...
echo [INFO] Open http://localhost:5173 in your browser
echo [INFO] Press Ctrl+C to stop
echo.
call npm run dev

pause

