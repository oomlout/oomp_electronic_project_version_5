@echo off
setlocal
call "%~dp0action_generate_mcp_assets.bat" --schematics-only %*
exit /b %errorlevel%
