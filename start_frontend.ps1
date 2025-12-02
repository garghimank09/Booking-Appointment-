# PowerShell script to start the frontend
Write-Host "Starting Frontend Development Server..." -ForegroundColor Green
Write-Host ""

# Navigate to frontend directory
Set-Location -Path "$PSScriptRoot\frontend"

# Run the frontend
npm run dev

