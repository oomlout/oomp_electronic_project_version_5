@echo off
rem Usage: action_main.bat [full^|convert^|match^|render^|readme] [board-folder]
rem Omit both arguments for the full Adafruit 2.8 TFT build. Use --help for details.
setlocal
cd /d "%~dp0" || exit /b 1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\run_board_logged.ps1" %*
exit /b %errorlevel%
