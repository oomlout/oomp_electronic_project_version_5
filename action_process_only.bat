@echo off
setlocal
cd /d "%~dp0" || exit /b 1
set "PYTHONUTF8=1"
set "PYTHONDONTWRITEBYTECODE=1"
if not defined KICAD_STABLE_CLI set "KICAD_STABLE_CLI=%LOCALAPPDATA%\Programs\KiCad-Python\10.0.8\bin\kicad-cli.exe"
if not defined KICAD_IMPORT_CLI set "KICAD_IMPORT_CLI=%ProgramFiles%\KiCad\10.99\bin\kicad-cli.exe"
if not defined FONTCONFIG_PATH set "FONTCONFIG_PATH=%ProgramFiles%\KiCad\10.99\etc\fonts"
set "KICAD_CLI=%KICAD_STABLE_CLI%"
echo [%date% %time%] Opening local processing queue. No AI or 3D rendering.
if not exist ".venv\Scripts\python.exe" (
    echo Missing project Python environment .venv\Scripts\python.exe
    exit /b 1
)
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "boards\ingestion\processing\console.ps1" %*
set "result=%errorlevel%"
echo [%date% %time%] Processor exited with code %result%.
exit /b %result%
