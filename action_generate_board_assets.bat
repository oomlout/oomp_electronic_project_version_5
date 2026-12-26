@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -u action_board_assets.py %*
) else (
    py -3 -u action_board_assets.py %*
)
exit /b %errorlevel%
