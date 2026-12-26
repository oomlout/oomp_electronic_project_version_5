@echo off
setlocal
title KiCad with OOMP - Dataset generator
pushd "%~dp0" || goto unavailable
set "OUT=E:\kicad_with_oomp"
if exist "builder\boards\kicad_with_oomp\working.py" (
    set "OUT=%CD%"
    cd builder || goto fail
)
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUNBUFFERED=1"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "HF_HUB_OFFLINE=1"
set "HF_DATASETS_OFFLINE=1"
set "OOMP_DATASET_CACHE=%LOCALAPPDATA%\OOMP\kicad_with_oomp"
echo KiCad with OOMP
echo Output: %OUT%
echo A heartbeat prints every 30 seconds during generation.
echo No generated tool calls will be executed. No training or uploads.
set "ENV=C:\gh\oomp_electronic_project_version_5\data_not_in_git\dataset-env"
if exist "%ENV%\Scripts\python.exe" if exist "%ENV%\installed.txt" (
    fc /b "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul
    if not errorlevel 1 goto build
)
set "ENV=%LOCALAPPDATA%\OOMP\kicad-with-oomp-py312"
if not exist "%ENV%\Scripts\python.exe" (
    echo Preparing a private Python 3.12 environment...
    py -3.12 -m venv "%ENV%" || goto fail
)
if exist "%ENV%\installed.txt" (
    fc /b "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul
    if not errorlevel 1 goto build
)
"%ENV%\Scripts\python.exe" -m pip install -r "dataset_generator\requirements.txt" requests || goto fail
"%ENV%\Scripts\python.exe" -m pip check || goto fail
copy /y "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul || goto fail
:build
"%ENV%\Scripts\python.exe" -B -u -m boards.kicad_with_oomp.working --output "%OUT%" %* || goto fail
popd
if "%~1"=="" pause
exit /b 0
:fail
echo Stopped. Review the messages above. Rerunning reuses the captured evidence.
echo Only folders with COMPLETE.json and no building- prefix are ready.
popd
if "%~1"=="" pause
exit /b 1
:unavailable
echo The dataset folder is unavailable.
if "%~1"=="" pause
exit /b 1
