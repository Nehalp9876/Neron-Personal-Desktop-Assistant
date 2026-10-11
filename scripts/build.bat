@echo off
echo ========================================
echo   Neron - Build Script
echo ========================================
echo.

cd /d "%~dp0.."

echo [1/3] Building frontend...
cd frontend
call npm run build
cd ..

echo.
echo [2/3] Building Electron app...
cd frontend
call npm run electron:build
cd ..

echo.
echo [3/3] Build complete!
echo.
echo Output: frontend/release/
pause

