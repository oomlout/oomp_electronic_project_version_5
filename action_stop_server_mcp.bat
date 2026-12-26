@echo off
setlocal
cd /d "%~dp0" || exit /b 1
"mcp_server\.venv\Scripts\python.exe" -m mcp_server stop %*
exit /b %errorlevel%
