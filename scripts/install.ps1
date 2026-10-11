# Neron Installation Script (Windows)
# Sets up Python backend and Node.js frontend dependencies

$ErrorActionPreference = "Stop"

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Neron - Installation Script" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

# --- Python Backend ---
Write-Host "[1/4] Setting up Python backend..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    Write-Host "  Creating virtual environment..."
    python -m venv venv
}

Write-Host "  Installing Python dependencies..."
& ".\venv\Scripts\pip.exe" install -r requirements.txt

# --- Environment ---
Write-Host "[2/4] Configuring environment..." -ForegroundColor Yellow
if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "  Created .env from .env.example" -ForegroundColor Green
    Write-Host "  ! Edit .env to add your API keys" -ForegroundColor Red
} else {
    Write-Host "  .env already exists" -ForegroundColor Green
}

# --- Frontend ---
Write-Host "[3/4] Setting up frontend..." -ForegroundColor Yellow
Set-Location "$root\frontend"
Write-Host "  Installing Node.js dependencies..."
npm install

# --- Done ---
Write-Host "[4/4] Installation complete!" -ForegroundColor Cyan
Set-Location $root
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "  1. Edit .env and add your API keys"
Write-Host "  2. Run .\scripts\run_backend.bat to start the backend"
Write-Host "  3. Run .\scripts\run_frontend.bat to start the frontend"
Write-Host ""

