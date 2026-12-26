@echo off
setlocal
title Register KiCad training group only
pushd "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PY=L:\oomp_lego\environments\qwen35\Scripts\python.exe"
echo This registers Foundation, Coarse and Refiner with the local Training Observatory.
echo No test, training or benchmark will be started.
if exist "kicad_trainer\plan.json" (
    echo This folder already has a training plan.
    goto done
)
if not exist "%PY%" (
    echo Open this batch on the training computer with the Qwen environment on L:.
    goto failed
)
"%PY%" -u "setup\registration\register.py" --curriculum "%CD%" --apply --no-smoke --local-monitor || goto failed
echo Registration complete. The three stages are queued for manual launch.
:done
popd
pause
exit /b 0
:failed
echo Registration did not finish. Check the monitor is open on this computer.
popd
pause
exit /b 1
