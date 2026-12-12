$root = Split-Path $PSScriptRoot -Parent
$python = Join-Path $root '.venv\Scripts\python.exe'
if (!(Test-Path -LiteralPath $python -PathType Leaf)) {
    [Console]::Error.WriteLine("Missing project interpreter: $python")
    exit 1
}

[Console]::WriteLine("OOMP matching without rendering in $root")
$env:PYTHONIOENCODING = 'utf-8'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)

# KiCad's Windows venv can launch pythonw.exe. Give it redirected streams
# so this launcher waits for the run and displays Python's output.
$ErrorActionPreference = 'Continue'
$LASTEXITCODE = 1
& $python -u (Join-Path $root 'action_run_normalized_eagle.py') --match-only --github-checkpoints @args 2>&1 |
    ForEach-Object { [Console]::WriteLine([string]$_) }
exit $LASTEXITCODE
