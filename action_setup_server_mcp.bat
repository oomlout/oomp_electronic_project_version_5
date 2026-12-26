@echo off
setlocal
cd /d "%~dp0" || exit /b 1
if not exist "mcp_server\.venv\Scripts\python.exe" (
    py -3.12 -m venv mcp_server\.venv || exit /b 1
)
"mcp_server\.venv\Scripts\python.exe" -m pip install -r mcp_server\requirements.txt || exit /b 1
"mcp_server\.venv\Scripts\python.exe" -m mcp_server call refresh_catalog
exit /b %errorlevel%
