@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u -m boards.build.working %*
) else (
    py -3 -u -m boards.build.working %*
)
exit /b %errorlevel%
