@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "PYTHONDONTWRITEBYTECODE=1"
set "PYTHONUTF8=1"
set "launcher=py -3"
where py >nul 2>&1 || set "launcher=python"
%launcher% -B -u -m boards.build.render_run.working %*
set "result=%errorlevel%"
popd
exit /b %result%
