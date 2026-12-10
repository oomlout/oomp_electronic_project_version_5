@echo off
call "%~dp0action_main.bat" render %*
exit /b %errorlevel%
