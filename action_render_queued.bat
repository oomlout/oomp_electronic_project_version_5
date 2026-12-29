@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
".venv\Scripts\python.exe" -u -m boards.build.render_queue.working %*
exit /b %errorlevel%
