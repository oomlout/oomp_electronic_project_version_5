@echo off
setlocal
call "%~dp0action_extend_kicad_with_oomp.bat" "%~1"
exit /b %errorlevel%
