@echo off
rem Process queued match changes first, then check other boards. Rebuild changed scenes and render missing or stale images.
call "%~dp0action_main.bat" render %*
exit /b %errorlevel%
