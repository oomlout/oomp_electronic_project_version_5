@echo off
rem Render saved scenes or prepare missing ones from converted boards and saved matches.
call "%~dp0action_main.bat" render %*
exit /b %errorlevel%
