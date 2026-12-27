@echo off
setlocal
cd /d "%~dp0.." || exit /b 1
set "PYTHONUTF8=1"
if not exist "mcp_server\.venv\Scripts\python.exe" (
    echo Run action_setup_server_mcp.bat first. 1>&2
    exit /b 1
)
if "%~1"=="" (
    echo Board browser     http://oompprojectmcp.bv:8900/
    echo Project MCP       http://oompprojectmcp.bv:8900/mcp
    echo Press Ctrl+C to stop.
    "mcp_server\.venv\Scripts\python.exe" -m mcp_server serve --host 0.0.0.0
) else (
    "mcp_server\.venv\Scripts\python.exe" -m mcp_server %*
)
exit /b %errorlevel%
