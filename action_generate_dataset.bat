@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
set "PIP_DISABLE_PIP_VERSION_CHECK=1"
set "HF_DATASETS_OFFLINE=1"
set "HF_HUB_OFFLINE=1"
set "ENV=data_not_in_git\dataset-env"
set "PY=%ENV%\Scripts\python.exe"
if not exist "%PY%" (
    echo Preparing isolated Python 3.12 environment...
    py -3.12 -m venv "%ENV%" || goto fail
)
if not exist "%ENV%\installed.txt" goto setup
fc /b "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul
if not errorlevel 1 goto build
:setup
echo Checking generator dependencies...
"%PY%" -m pip install -q -r "dataset_generator\requirements.txt" || goto fail
"%PY%" -m pip check || goto fail
copy /y "dataset_generator\requirements.txt" "%ENV%\installed.txt" >nul || goto fail
:build
"%PY%" -m dataset_generator.working %* || goto fail
echo Finished. No files were uploaded.
if "%~1"=="" pause
exit /b 0
:fail
echo Dataset build failed. Look above for the error. No existing release was overwritten.
if "%~1"=="" pause
exit /b 1
