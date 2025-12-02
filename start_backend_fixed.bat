@echo off
echo ========================================
echo Starting Backend API Server
echo ========================================
echo.

REM Get the directory where this batch file is located
cd /d "%~dp0"

echo Current directory: %CD%
echo.

REM Check if api.py exists
if exist api.py (
    echo Found api.py, starting server...
    echo.
    python api.py
) else (
    echo ERROR: api.py not found!
    echo Current directory: %CD%
    echo.
    echo Please make sure you're running this from the project root.
    pause
    exit /b 1
)

