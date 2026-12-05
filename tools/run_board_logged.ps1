param(
    [string]$Action = 'full',
    [string]$Board = 'oomp_project_github_adafruit_2_8_tft_breakout_pcb_adafruit_2_8_tft_breakout_current',
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$Options
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$usage = @'
Usage: action_main.bat [full|convert|match|render|readme] [board-folder]
Default: full workflow on the Adafruit 2.8 TFT Breakout.
  full     Convert sources, match, build documentation and fabrication outputs, render, write README.
  convert  Import Eagle or copy native KiCad sources to original_converted.
  match    Extract and match the previously converted board. Publish counts and match evidence.
  render   Render the previously matched board and save front, back, isometric, populated and studio views.
  readme   Write the board-root README from the available published results.
Every 100 distinct successful boards are committed and pushed to origin/main.
Each shortcut takes an optional board-folder. Each run writes to parts/<board-folder>/log/.
'@
$helpFlags = @('help','-h','--help','/?')
if ($Action -in $helpFlags -or $Board -in $helpFlags -or ($Options.Count -eq 1 -and $Options[0] -in $helpFlags)) {
    Write-Output $usage
    exit 0
}
if ($Action -notin @('full','convert','match','render','readme') -or $Options -or $Board -notmatch '^oomp_project_[a-zA-Z0-9_-]+$') {
    [Console]::Error.WriteLine($usage)
    exit 2
}
$boardPath = Join-Path (Join-Path $root 'parts') $board
$Action = $Action.ToLowerInvariant()
if (!(Test-Path -LiteralPath $boardPath -PathType Container)) { throw "Missing board: $boardPath" }
$logs = [IO.Directory]::CreateDirectory((Join-Path $boardPath 'log'))
$logPath = Join-Path $logs.FullName ('run-{0}-{1}.log' -f (Get-Date -Format 'yyyyMMdd-HHmmss-fff'), $PID)
$writer = [IO.StreamWriter]::new($logPath, $false, [Text.UTF8Encoding]::new($false))
$writer.AutoFlush = $true
function Write-RunLine([string]$Line) {
    $Line = $Line -replace '^(\s*)\[\d\d:\d\d:\d\d\] ', '$1'
    $indent = [regex]::Match($Line, '^\s*').Value
    $message = '{0}[{1}] {2}' -f $indent, (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff zzz'), $Line.TrimStart()
    $writer.WriteLine($message)
    [Console]::WriteLine($message)
}
$code = 1
$elapsed = [Diagnostics.Stopwatch]::StartNew()
try {
    Write-RunLine "Board: $board"
    Write-RunLine "    Action: $Action"
    Write-RunLine "Log: $logPath"
    $python = Join-Path $root '.venv\Scripts\python.exe'
    if (!(Test-Path -LiteralPath $python)) { throw "Missing project interpreter: $python" }
    $env:PYTHONIOENCODING = 'utf-8'
    [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
    # Windows PowerShell represents native stderr as ErrorRecord objects.
    $ErrorActionPreference = 'Continue'
    & $python -u (Join-Path $root 'action_run_normalized_eagle.py') $board --action $Action --github-checkpoints 2>&1 |
        ForEach-Object { Write-RunLine ([string]$_) }
    $code = $LASTEXITCODE
} catch {
    Write-RunLine "Failed: $_"
} finally {
    Write-RunLine ("Finished in {0:n1}s with exit code {1}" -f $elapsed.Elapsed.TotalSeconds, $code)
    $writer.Dispose()
}
exit $code
