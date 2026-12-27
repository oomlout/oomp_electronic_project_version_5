param(
    [string]$Action = 'full',
    [string]$Board = 'all',
    [Parameter(ValueFromRemainingArguments=$true)][string[]]$Options
)
$ErrorActionPreference = 'Stop'
$root = Split-Path $PSScriptRoot -Parent
$usage = @'
Usage: action_main.bat [full|setup|convert|match|clear-match|render|readme] [all|board-folder]
Default: full workflow on all migrated boards with source files, in folder-name order.
  full     Convert sources, match, build documentation and fabrication outputs, render, write README.
  setup    Run the full workflow and save a Blender scene without rendering it.
  convert  Import Eagle or copy native KiCad sources to original_converted.
  match    Extract and match converted boards with changed inputs or missing results.
  clear-match  Remove published match results so the next match run rebuilds them.
  render   Skip current images, rebuild changed scenes, and refresh board READMEs as needed.
  readme   Write the board-root README from the available published results.
Every 100 distinct successful boards are committed and pushed to origin/main.
Pass a board-folder to run one board. Stage shortcuts skip boards missing prerequisite outputs. Each run writes to parts/<board-folder>/log/.
'@
$helpFlags = @('help','-h','--help','/?')
if ($Action -in $helpFlags -or $Board -in $helpFlags -or ($Options.Count -eq 1 -and $Options[0] -in $helpFlags)) {
    Write-Output $usage
    exit 0
}
if ($Action -notin @('full','setup','convert','match','clear-match','render','readme') -or $Options -or ($Board -ne 'all' -and $Board -notmatch '^oomp_project_[a-zA-Z0-9_-]+$')) {
    [Console]::Error.WriteLine($usage)
    exit 2
}
$Action = $Action.ToLowerInvariant()
$parts = Join-Path $root 'parts'
$python = Join-Path $root '.venv\Scripts\python.exe'
if (!(Test-Path -LiteralPath $python -PathType Leaf)) { throw "Missing project interpreter: $python" }
$env:PYTHONIOENCODING = 'utf-8'
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)

function Get-SkipReason([string]$BoardPath) {
    $normalized = Join-Path $BoardPath 'oomp_normalized'
    if ($Action -in 'full','setup','convert') {
        $record = Join-Path $root ('config/part_details/' + (Split-Path -Leaf $BoardPath))
        if ((Test-Path -LiteralPath "$record/working.yaml" -PathType Leaf) -and
            ((Test-Path -LiteralPath "$record/original/working.kicad_pcb" -PathType Leaf) -or
            ((Test-Path -LiteralPath "$record/original/working.brd" -PathType Leaf) -and
             (Test-Path -LiteralPath "$record/original/working.sch" -PathType Leaf)))) {
            return
        }
    }
    if (!(Test-Path -LiteralPath "$normalized/original/source_manifest.yaml" -PathType Leaf)) {
        return 'missing normalized source manifest'
    }
    if ($Action -in 'full','setup','convert') {
        if (!(Test-Path -LiteralPath "$normalized/original/working.kicad_pcb" -PathType Leaf) -and
            !((Test-Path -LiteralPath "$normalized/original/working.brd" -PathType Leaf) -and
              (Test-Path -LiteralPath "$normalized/original/working.sch" -PathType Leaf))) {
            return 'missing native KiCad PCB or paired Eagle sources'
        }
    }
    if ($Action -eq 'readme' -and !(Test-Path -LiteralPath "$normalized/oomp/matches.json" -PathType Leaf)) {
        return 'run matching first'
    }
}

function Write-RunLine([string]$Line) {
    $Line = $Line -replace '^(\s*)\[\d\d:\d\d:\d\d\] ', '$1'
    $indent = [regex]::Match($Line, '^\s*').Value
    $message = '{0}[{1}] {2}' -f $indent, (Get-Date -Format 'yyyy-MM-dd HH:mm:ss.fff zzz'), $Line.TrimStart()
    $writer.WriteLine($message)
    [Console]::WriteLine($message)
}
function Invoke-LoggedBoard([System.IO.DirectoryInfo]$Directory) {
    $logs = [IO.Directory]::CreateDirectory((Join-Path $Directory.FullName 'log'))
    $logPath = Join-Path $logs.FullName ('run-{0}-{1}.log' -f (Get-Date -Format 'yyyyMMdd-HHmmss-fff'), $PID)
    $writer = [IO.StreamWriter]::new($logPath, $false, [Text.UTF8Encoding]::new($false))
    $writer.AutoFlush = $true
    $code = 1
    $elapsed = [Diagnostics.Stopwatch]::StartNew()
    try {
        Write-RunLine "Board: $($Directory.Name)"
        Write-RunLine "    Action: $Action"
        Write-RunLine "Log: $logPath"
        # Windows PowerShell represents native stderr as ErrorRecord objects.
        $ErrorActionPreference = 'Continue'
        & $python -u (Join-Path $root 'action_run_normalized_eagle.py') $Directory.Name --action $Action --github-checkpoints 2>&1 |
            ForEach-Object { Write-RunLine ([string]$_) }
        $code = $LASTEXITCODE
    } catch {
        Write-RunLine "Failed: $_"
    } finally {
        Write-RunLine ("Finished in {0:n1}s with exit code {1}" -f $elapsed.Elapsed.TotalSeconds, $code)
        $writer.Dispose()
    }
    return $code
}

if ($Action -in 'match','render' -or ($Action -in 'convert','clear-match' -and $Board -eq 'all')) {
    # Pipe console streams explicitly for the bundled KiCad Python on Windows.
    $ErrorActionPreference = 'Continue'
    & $python -u (Join-Path $root 'action_run_normalized_eagle.py') $Board --action $Action --github-checkpoints 2>&1 |
        ForEach-Object { [Console]::WriteLine([string]$_) }
    exit $LASTEXITCODE
}

if ($Board -ne 'all') {
    $directory = Get-Item -LiteralPath (Join-Path $parts $Board)
    if (!$directory.PSIsContainer) { throw "Missing board folder: $Board" }
    $code = Invoke-LoggedBoard $directory
    exit $code
}

$boards = @(Get-ChildItem -LiteralPath $parts -Directory -Filter 'oomp_project_*' | Sort-Object Name)
$completed = 0
$skipped = 0
$failed = [System.Collections.Generic.List[string]]::new()
$prepareLibrary = $Action -in 'full','setup'
for ($i = 0; $i -lt $boards.Count; $i++) {
    $directory = $boards[$i]
    $label = "[$($i + 1)/$($boards.Count)] $Action $($directory.Name)"
    $reason = Get-SkipReason $directory.FullName
    if ($reason) {
        Write-Host "$label | skipped: $reason"
        $skipped++
        continue
    }
    if ($prepareLibrary) {
        # Index once for the queue, even though each board has a separate interpreter.
        $token = & $python -u (Join-Path $root 'action_sync_component_catalog.py') --batch |
            ForEach-Object { if ($_ -match '^[a-f0-9]{64}$') { $_ } else { Write-Host $_ } }
        if ($LASTEXITCODE -ne 0 -or !$token) {
            throw 'Could not prepare the OOMP component library.'
        }
        $env:OOMP_PROJECT_BATCH_INDEX = $token
        $prepareLibrary = $false
    }
    Write-Host "$label | starting"
    try {
        $code = Invoke-LoggedBoard $directory
    } catch {
        Write-Host "$label | failed: $_"
        $code = 1
    }
    if ($code -eq 0) {
        $completed++
    } elseif ($code -eq 3) {
        Write-Host "$label | queue stopped on Git checkpoint failure. See the board log."
        exit $code
    } elseif ($code -in 130,-1073741510) {
        Write-Host "$label | interrupted"
        exit $code
    } else {
        $failed.Add($directory.Name)
    }
}
Write-Host "Finished $Action | $completed completed, $skipped skipped, $($failed.Count) failed."
foreach ($name in $failed) { Write-Host "    Failed: $name" }
if ($failed.Count -or !$completed) { exit 1 }
exit 0
