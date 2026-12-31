@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
echo [%date% %time%] Component YAML migration. No Git, matching or rendering.
if not exist ".venv\Scripts\python.exe" (
    echo Missing project environment .venv\Scripts\python.exe
    exit /b 1
)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "boards\matching\component_records\rollout\console.ps1" %*
set "result=%errorlevel%"
echo.
if "%result%"=="130" (
    echo [%date% %time%] PAUSED - Run action_migrate_components.bat again to resume.
) else if not "%result%"=="0" (
    echo [%date% %time%] MIGRATION STOPPED WITH ERRORS - Exit code %result%.
    echo Check the messages above and data_not_in_git\component_rollout\events.jsonl
) else if /i "%~1"=="--stop" (
    echo [%date% %time%] Stop requested.
) else if /i "%~1"=="--dry-run" (
    echo [%date% %time%] Preview finished.
) else (
    echo [%date% %time%] FINISHED - Component YAML migration completed successfully.
)
exit /b %result%
