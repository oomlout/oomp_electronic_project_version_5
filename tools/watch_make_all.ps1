param([switch]$Once, [switch]$Stop, [switch]$WatchOnly)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$folder = Join-Path $root 'data_not_in_git\make_all'
$owner = Join-Path $folder 'worker.pid'
$progressPath = Join-Path $folder 'progress.log'

function Get-BuildWorker {
    if (![IO.File]::Exists($owner)) { return }
    $workerId = 0
    try { $value = [IO.File]::ReadAllText($owner) } catch [IO.FileNotFoundException] { return }
    if (![int]::TryParse($value, [ref]$workerId)) { return }
    $p = Get-Process -Id $workerId -ErrorAction SilentlyContinue
    if ($p -and $p.ProcessName -in 'python','pythonw' -and $p.StartTime -le [IO.File]::GetLastWriteTime($owner)) {
        return $p
    }
}

function Request-BuildStop($worker) {
    if (!$worker.HasExited) {
        [IO.File]::WriteAllText((Join-Path $folder "stop-$($worker.Id)"), 'stop')
        Write-Host 'Stop requested. Waiting for the current board, catalogue step or Git batch to finish.'
    }
}

# Read Ctrl+C as a console key. A separate hidden worker cannot receive the
# watcher's console signal directly. Restore the caller's console on exit.
$interactive = !$Once -and !$Stop -and ![Console]::IsInputRedirected
$worker = $null
$launcher = $null
$done = $false
$reader = $null
if ($interactive) {
    $previousMode = [Console]::TreatControlCAsInput
    [Console]::TreatControlCAsInput = $true
}
try {
    $worker = Get-BuildWorker
    if (!$worker) {
        if ($Once -or $Stop -or $WatchOnly) {
            Write-Host 'No make_all build running in this checkout.'
            exit 0
        }
        [IO.Directory]::CreateDirectory($folder) | Out-Null
        $logName = "run-$(Get-Date -Format yyyyMMdd-HHmmss)-$PID.log"
        $logPath = Join-Path $folder $logName
        Write-Host "Starting make_all.bat with rendering deferred. Full output in $logPath"
        Write-Host 'After the build, repository changes will be committed and pushed in stages, even on errors.'
        $command = '/d /c make_all.bat --commit-in-stages > "data_not_in_git\make_all\' + $logName + '" 2>&1'
        $launcher = Start-Process -FilePath $env:ComSpec -ArgumentList $command -WorkingDirectory $root -WindowStyle Hidden -PassThru
        do {
            Start-Sleep -Milliseconds 250
            $worker = Get-BuildWorker
        } while (!$worker -and !$launcher.HasExited)
        if (!$worker) {
            if (Test-Path -LiteralPath $logPath) { Get-Content -LiteralPath $logPath -Tail 20 -Encoding UTF8 }
            exit $launcher.ExitCode
        }
    } elseif ($Stop) {
        Request-BuildStop $worker
        exit 0
    } else {
        Write-Host "Attached to the existing build in $root"
    }

    Write-Host "Watching process $($worker.Id) started $($worker.StartTime)"
    if (!$Once) {
        Write-Host 'Press Ctrl+C or Q for a safe stop. Close this window to detach.'
    }
    $boards = [IO.Directory]::GetDirectories((Join-Path $root 'parts'), 'oomp_project_github_*')
    $nextReport = [datetime]::MinValue
    $firstRead = $true
    $reader = [IO.StreamReader]::new([IO.FileStream]::new($progressPath, 'Open', 'Read', 'ReadWrite,Delete'), [Text.Encoding]::UTF8)
    do {
        $done = $worker.HasExited
        if ($firstRead) {
            $firstRead = $false
            $recent = $reader.ReadToEnd() -split "\r?\n" | Select-Object -Last 12
            foreach ($line in $recent) { if ($line) { Write-Host $line } }
        } else {
            while ($null -ne ($line = $reader.ReadLine())) { Write-Host $line }
        }
        if ($done) { break }
        if ((Get-Date) -ge $nextReport) {
            $pending = 0
            foreach ($b in $boards) {
                if ([IO.File]::Exists("$b\data_not_in_git\match_refresh.pending")) { $pending++ }
            }
            Write-Host "[$(Get-Date -Format HH:mm:ss)] $pending of $($boards.Length) match refresh requests pending"
            $nextReport = (Get-Date).AddSeconds(15)
        }
        if ($Once) { exit 0 }
        if ($interactive -and [Console]::KeyAvailable) {
            $key = [Console]::ReadKey($true)
            if ($key.Key -eq 'Q' -or $key.KeyChar -eq [char]3 -or
                ($key.Key -eq 'C' -and ($key.Modifiers -band [ConsoleModifiers]::Control))) {
                Request-BuildStop $worker
            }
        }
        Start-Sleep -Milliseconds 500
    } while ($true)
} finally {
    if ($reader) { $reader.Dispose() }
    if ($interactive) {
        [Console]::TreatControlCAsInput = $previousMode
        # A host can cancel the PowerShell pipeline instead of delivering a key.
        if (!$done -and $worker -and !$worker.HasExited) { Request-BuildStop $worker }
    }
}
Write-Host 'Build process exited. This watcher will not restart it.'
if ($launcher) {
    $launcher.WaitForExit()
    if ($launcher.ExitCode -ne 0 -and $launcher.ExitCode -ne 130) {
        Get-Content -LiteralPath $logPath -Tail 15 -Encoding UTF8
    }
    exit $launcher.ExitCode
}
