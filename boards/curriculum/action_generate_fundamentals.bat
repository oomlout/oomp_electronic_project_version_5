@echo off
setlocal
title KiCad fundamentals and curriculum builder
pushd "%~dp0fundamentals_builder" || goto unavailable
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUNBUFFERED=1"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "HF_DATASETS_OFFLINE=1"
set "HF_HUB_OFFLINE=1"
echo KiCad fundamentals - 3,750 practice projects plus the original designs
echo Output folder: %~dp0
echo This builds the datasets only. It will not start training.
echo Progress prints during the build, plus a heartbeat every 30 seconds.
set "ENV=C:\gh\oomp_electronic_project_version_5\data_not_in_git\dataset-env"
if exist "%ENV%\Scripts\python.exe" if exist "%ENV%\installed.txt" (
    fc /b "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul
    if not errorlevel 1 goto build
)
set "ENV=%LOCALAPPDATA%\OOMP\kicad-builder-py312"
if not exist "%ENV%\Scripts\python.exe" (
    echo Preparing an isolated Python 3.12 environment on this computer...
    py -3.12 -m venv "%ENV%" || goto fail
)
if exist "%ENV%\installed.txt" (
    fc /b "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul
    if not errorlevel 1 goto build
)
echo Installing generator requirements in the private environment...
"%ENV%\Scripts\python.exe" -m pip install -r "dataset_generator\requirements.txt" || goto fail
"%ENV%\Scripts\python.exe" -m pip check || goto fail
copy /y "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul || goto fail
:build
"%ENV%\Scripts\python.exe" -u -m boards.curriculum.shared %* || goto fail
popd
if "%~1"=="" pause
exit /b 0
:fail
popd
echo Build stopped. Review the error above. Existing training runs are unchanged.
if "%~1"=="" pause
exit /b 1
:unavailable
echo Keep this file beside the fundamentals_builder folder on the dataset drive.
if "%~1"=="" pause
exit /b 1
