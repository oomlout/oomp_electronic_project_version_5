@echo off
setlocal
title OOMP make_all progress
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0tools\watch_make_all.ps1" %*
set "result=%errorlevel%"
if "%~1"=="" if not "%result%"=="130" pause
exit /b %result%
