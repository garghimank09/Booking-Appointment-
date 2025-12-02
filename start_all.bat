@echo off
echo Starting both Backend and Frontend servers...
echo.
start "Backend API" cmd /k "python api.py"
timeout /t 2 /nobreak >nul
start "Frontend Dev Server" cmd /k "cd frontend && npm run dev"
echo.
echo Both servers are starting in separate windows.
echo Backend: http://localhost:5000
echo Frontend: http://localhost:3000
echo.
pause

