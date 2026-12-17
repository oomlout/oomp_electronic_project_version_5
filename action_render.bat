@echo off
rem Check each board's render inputs. Rebuild changed scenes and render missing or stale images.
call "%~dp0action_main.bat" render %*
exit /b %errorlevel%
