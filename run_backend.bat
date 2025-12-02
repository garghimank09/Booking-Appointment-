@echo off
echo ========================================
echo Starting Backend API Server
echo ========================================
echo.

cd /d "%~dp0"
python api.py

if errorlevel 1 (
    echo.
    echo ========================================
    echo ERROR: Backend failed to start
    echo ========================================
    echo.
    echo Make sure you have installed all dependencies:
    echo   pip install -r requirements.txt
    echo.
    pause
)

