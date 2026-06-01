@echo off
cd /d %~dp0

echo Starting Poetry Web Platform...
echo.

REM 检查端口是否被占用
netstat -ano | findstr :8000 | findstr LISTENING >nul 2>&1
if not errorlevel 1 (
    echo Warning: Port 8000 is already in use!
    echo.
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
        echo Killing process PID: %%a
        taskkill /F /PID %%a >nul 2>&1
    )
)

echo Opening browser...
start http://localhost:8000
echo.
echo Server starting... Press Ctrl+C to stop.
echo.

uv run python server.py

if errorlevel 1 (
    echo.
    echo ERROR: Server failed to start!
)

pause
