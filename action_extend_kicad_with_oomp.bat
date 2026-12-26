@echo off
setlocal EnableExtensions
title Extend KiCad with OOMP - Dataset only
set "ROOT=%~dp0"
if not exist "%ROOT%boards\practical\working.py" set "ROOT=C:\gh\oomp_electronic_project_version_5\"
pushd "%ROOT%" || goto missing
set "PY=data_not_in_git\dataset-env\Scripts\python.exe"
set "PYTHONUTF8=1"
set "HF_HUB_OFFLINE=1"
echo KiCad with OOMP - Extend 458,474 conversations and keep 57,794 preference pairs
echo Output E:\kicad_with_oomp\release-joint-v3
echo A heartbeat appears every 30 seconds during capture.
echo Create E:\kicad_with_oomp\PAUSE to stop after an exercise. Remove it and rerun to resume.
if not exist "boards\practical\working.py" goto fail
if not exist "%PY%" goto fail
if not exist "data_not_in_git\kicad-trainer-test\Scripts\python.exe" goto fail
if /i "%~1"=="check" (
    "%PY%" -B -X utf8 -m boards.practical.check_joint
    if errorlevel 1 (
        popd
        exit /b 1
    )
    popd
    exit /b 0
)
if not "%~1"=="" goto fail
if not exist "E:\kicad_with_oomp\" goto fail
"%PY%" -B -X utf8 -u -m boards.practical.working --build
if errorlevel 1 goto fail
popd
echo Generator stopped normally. Check COMPLETE.json before using a release.
pause
exit /b 0
:fail
popd
:missing
echo Generation stopped. Check the preceding error, E: and the prepared project computer.
echo Completed exercises are checkpointed locally. No training has been launched.
pause
exit /b 1
