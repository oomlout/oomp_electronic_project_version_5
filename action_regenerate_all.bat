@echo off
setlocal
cd /d "%~dp0"
echo Starting a full workbook rebuild in "%CD%"
set "PYTHONUNBUFFERED=1"
if exist "%~dp0.venv\Scripts\python.exe" (
    "%~dp0.venv\Scripts\python.exe" "%~dp0action_regenerate_all.py" %*
) else (
    where py >nul 2>nul
    if errorlevel 1 (
        python "%~dp0action_regenerate_all.py" %*
    ) else (
        py -3 "%~dp0action_regenerate_all.py" %*
    )
)
exit /b %errorlevel%
