@echo off
call "%~dp0action_main.bat" setup %*
exit /b %errorlevel%
