@echo off
setlocal
cd /d "%~dp0"

rem Keep this launcher limited to extraction and matching, even when options
rem are passed through to the main generator.
:check_args
if "%~1"=="" goto run
for /f "tokens=1 delims==" %%A in ("%~1") do (
    if /i "%%A"=="--stage" goto unsupported
    if /i "%%A"=="--blender" goto unsupported
    if /i "%%A"=="--images" goto unsupported
    if /i "%%A"=="--production" goto unsupported
    if /i "%%A"=="--ibom" goto unsupported
    if /i "%%A"=="--replay" goto unsupported
    if /i "%%A"=="--populate-only" goto unsupported
)
shift
goto check_args

:unsupported
echo This launcher only runs extraction and matching. Unsupported option: %~1
exit /b 2

:run
call "%~dp0action_generate.bat" --stage match %*
exit /b %errorlevel%
