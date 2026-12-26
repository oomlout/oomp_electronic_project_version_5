@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "HF_PY=C:\gh\oomp_electronic_project_version_5\data_not_in_git\dataset-env\Scripts\python.exe"
if exist "%HF_PY%" (
    "%HF_PY%" -B -u upload_private.py --upload
) else (
    py -3.12 -B -u upload_private.py --upload
)
set "RC=%ERRORLEVEL%"
popd
pause
exit /b %RC%
