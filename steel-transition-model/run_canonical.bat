@echo off
title Canonical Runs — CPS + NZS
cd /d %~dp0

echo.
echo  =========================================
echo   Running canonical CPS scenario ...
echo  =========================================
python -m steel_model.run --config configs/runs/mode_b_policy_cps.yaml
if errorlevel 1 (
    echo  [ERROR] CPS run failed — check output above.
    pause
    exit /b 1
)

echo.
echo  =========================================
echo   Running canonical NZS scenario ...
echo  =========================================
python -m steel_model.run --config configs/runs/mode_b_policy_nzs.yaml
if errorlevel 1 (
    echo  [ERROR] NZS run failed — check output above.
    pause
    exit /b 1
)

echo.
echo  Both runs complete. Refresh the frontend to see updated results.
echo.
pause
