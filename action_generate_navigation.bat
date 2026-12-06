@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u action_generate_navigation.py %*
) else (
    where py >nul 2>nul
    if errorlevel 1 (
        python -u action_generate_navigation.py %*
    ) else (
        py -3 -u action_generate_navigation.py %*
    )
)
exit /b %errorlevel%
