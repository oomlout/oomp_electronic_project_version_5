@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
if not exist "mcp_server\.venv\Scripts\python.exe" (
    echo Run action_setup_server_mcp.bat first.
    exit /b 1
)
"mcp_server\.venv\Scripts\python.exe" -u -m mcp_server.generate.working %*
exit /b %errorlevel%
