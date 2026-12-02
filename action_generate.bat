@echo off
setlocal
cd /d "%~dp0"
echo OOMP workbook generator in "%CD%"
set "PYTHONUNBUFFERED=1"
if exist "%~dp0.venv\Scripts\python.exe" (
    "%~dp0.venv\Scripts\python.exe" "%~dp0action_generate.py" %*
) else (
    where py >nul 2>nul
    if errorlevel 1 (
        python "%~dp0action_generate.py" %*
    ) else (
        py -3 "%~dp0action_generate.py" %*
    )
)
exit /b %errorlevel%
