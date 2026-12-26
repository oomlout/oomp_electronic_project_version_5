@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u action_sync_component_catalog.py %*
) else (
    py -3 -u action_sync_component_catalog.py %*
)
exit /b %errorlevel%
