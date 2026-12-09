@echo off
title India Steel Lab — Launcher
echo.
echo  =========================================
echo   India Steel Transition Lab
echo  =========================================
echo.
echo  Starting backend  (port 8000) ...
start "Backend  [API :8000]" cmd /k "cd /d D:\niti\steel-transition-model && python -m uvicorn webapp.app.main:app --reload --port 8000"

timeout /t 2 /nobreak >nul

echo  Starting frontend (port 3000) ...
start "Frontend [UI  :3000]" cmd /k "cd /d D:\niti\steel-transition-model\frontend && npm run dev"

echo.
echo  Both servers starting in separate windows.
echo  Open http://localhost:3000 once frontend is ready.
echo.
pause
