@echo off
setlocal
title KiCad foundation training
pushd "%~dp0" || goto unavailable
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUNBUFFERED=1"
set "HF_HUB_OFFLINE=1"
set "TRANSFORMERS_OFFLINE=1"
set "TOKENIZERS_PARALLELISM=false"
set "KICAD_PY=L:\oomp_lego\environments\qwen35\Scripts\python.exe"
echo KiCad foundation - Training Observatory
echo Foreground trainer. A heartbeat prints every 30 seconds, even during loading.
echo Use Ctrl+C once and wait for the next safe stop. Keep this window open.
if not exist "%KICAD_PY%" goto host
"%KICAD_PY%" -u "kicad_trainer\working.py" foundation
set "RESULT=%ERRORLEVEL%"
if "%RESULT%"=="0" echo foundation complete. See the Training Observatory for results.
if not "%RESULT%"=="0" echo Stopped or failed. Review the log above before continuing.
popd
pause
exit /b %RESULT%
:host
echo Run this batch on the training host with the registered Qwen environment.
popd
:unavailable
echo The training host or dataset folder is unavailable.
pause
exit /b 1
