# PowerShell script to start the backend API
Write-Host "Starting Flask API Server..." -ForegroundColor Green
Write-Host ""

# Get the directory where this script is located
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $scriptPath) {
    $scriptPath = Get-Location
}

# Navigate to project root (handles spaces in path)
Set-Location -Path $scriptPath
Write-Host "Current directory: $(Get-Location)" -ForegroundColor Gray
Write-Host ""

# Check if api.py exists
if (Test-Path "api.py") {
    Write-Host "Found api.py, starting server..." -ForegroundColor Green
    python api.py
} else {
    Write-Host "ERROR: api.py not found in current directory!" -ForegroundColor Red
    Write-Host "Current directory: $(Get-Location)" -ForegroundColor Yellow
    Write-Host "Please run this script from the project root directory." -ForegroundColor Yellow
    pause
}

