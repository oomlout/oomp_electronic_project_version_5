@echo off
setlocal
cd /d "%~dp0" || exit /b 1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\run_adafruit_tft_logged.ps1" %*
exit /b %errorlevel%
