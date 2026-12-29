@echo off
setlocal
cd /d "%~dp0" || exit /b 1
rem Resume without resetting matches. The watcher passes --commit-in-stages for Git sync.
call "%~dp0make.bat" all --skip-render %*
set "result=%errorlevel%"
echo.
echo Local build finished with exit code %result%.
exit /b %result%
