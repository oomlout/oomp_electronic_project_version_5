
param(
    [int]$BatchSize = 10000,
    [string]$Remote = "origin",
    [string]$StopFile = ""
)

$ErrorActionPreference = "Stop"

function Test-BatchStop {
    if ($StopFile -and (Test-Path -LiteralPath $StopFile)) {
        Write-Host "Stopped before the next Git operation."
        exit 130
    }
}

Test-BatchStop
# Confirm we're inside a Git repository
git rev-parse --is-inside-work-tree *> $null
if ($LASTEXITCODE -ne 0) {
    throw "Not inside a Git repository."
}

# Identify the current branch
$Branch = (git branch --show-current).Trim()
if (-not $Branch) {
    throw "Cannot determine current branch."
}

# Check for unfinished merges/rebases
$GitDir = (git rev-parse --git-dir).Trim()
if ((Test-Path "$GitDir/MERGE_HEAD") -or
    (Test-Path "$GitDir/rebase-merge") -or
    (Test-Path "$GitDir/rebase-apply")) {
    throw "Finish the current merge or rebase first."
}

# Push existing commits first, so batching starts
# from a clean remote state.
Test-BatchStop
Write-Host "Pushing existing commits..." -ForegroundColor Cyan
git push $Remote $Branch
if ($LASTEXITCODE -ne 0) {
    throw "Initial push failed. No files changed."
}

# Git for Windows emits UTF-8 paths with -z. Windows PowerShell otherwise
# decodes native output using the console's current code page.
$PreviousEncoding = [Console]::OutputEncoding
try {
    [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
    $Raw = git ls-files --modified --deleted --others --exclude-standard -z
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to list changed files."
    }

    # Both sides of a staged rename must be included after the index reset.
    $StagedRaw = git diff --cached --no-renames --name-only -z
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to list staged files."
    }
}
finally {
    [Console]::OutputEncoding = $PreviousEncoding
}

$Files = @(($Raw, $StagedRaw) -split "`0" | Where-Object { $_ -ne "" } | Sort-Object -Unique)

$Total = $Files.Count

if ($Total -eq 0) {
    Write-Host "Nothing to commit. All done!" -ForegroundColor Green
    exit 0
}

$TotalBatches = [math]::Ceiling($Total / $BatchSize)
$CommittedBatches = 0

Write-Host "Found $Total files." -ForegroundColor Cyan
Write-Host "Processing $TotalBatches batches of up to $BatchSize files (commit + push per batch)."

# Ensure batching is strict even if something was already staged before running.
# This only resets the index (staging area), not working-tree file contents.
Test-BatchStop
git reset
if ($LASTEXITCODE -ne 0) {
    throw "Failed to reset index before batch processing."
}

for ($Start = 0; $Start -lt $Total; $Start += $BatchSize) {
    Test-BatchStop
    $End = [math]::Min($Start + $BatchSize, $Total)
    $BatchNumber = [int]($Start / $BatchSize) + 1
    $Batch = @($Files[$Start..($End - 1)])

    Write-Host ""
    Write-Host "========================================"
    Write-Host "Batch $BatchNumber / $TotalBatches"
    Write-Host "Files $($Start + 1) to $End of $Total"
    Write-Host "========================================" -ForegroundColor Yellow

    # Skip stale paths that no longer exist and are not tracked.
    $ValidBatch = @()
    foreach ($File in $Batch) {
        if (Test-Path -LiteralPath $File) {
            $ValidBatch += $File
            continue
        }

        # A missing untracked path is an expected empty result. Keep tracked
        # deletions and treat characters like square brackets literally.
        $Tracked = git --literal-pathspecs ls-files --cached -- "$File"
        if ($LASTEXITCODE -ne 0) {
            throw "Failed to check whether Git tracks $File."
        }
        if ($Tracked) {
            $ValidBatch += $File
        }
        else {
            Write-Host "Skipping stale path: $File" -ForegroundColor DarkYellow
        }
    }

    if ($ValidBatch.Count -eq 0) {
        Write-Host "No valid paths left in this batch."
        continue
    }

    Test-BatchStop
    $TempFile = [IO.Path]::GetTempFileName()
    try {
        $PathBytes = foreach ($File in $ValidBatch) {
            [Text.Encoding]::UTF8.GetBytes(
                ":(literal)$File"
            )
            [byte]0
        }

        [IO.File]::WriteAllBytes(
            $TempFile,
            [byte[]]@($PathBytes)
        )

        git add -A `
            --pathspec-from-file="$TempFile" `
            --pathspec-file-nul

        if ($LASTEXITCODE -ne 0) {
            throw "Git add failed while staging batch $BatchNumber of $TotalBatches."
        }
    }
    finally {
        Remove-Item $TempFile -ErrorAction SilentlyContinue
    }

    $StagedCount = @(
        git diff --cached --name-only | Where-Object { $_ -ne "" }
    ).Count

    if ($StagedCount -gt $ValidBatch.Count) {
        throw "Batch $BatchNumber staged $StagedCount files, expected at most $($ValidBatch.Count). Stopping to avoid oversized commit."
    }

    git diff --cached --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host "No staged changes in this batch."
        continue
    }

    $Message = "Batch $BatchNumber of $TotalBatches - $($ValidBatch.Count) files"
    git commit -m $Message

    if ($LASTEXITCODE -ne 0) {
        throw "Commit failed at batch $BatchNumber"
    }

    Write-Host "Pushing batch $BatchNumber..." -ForegroundColor Cyan
    git push $Remote $Branch

    if ($LASTEXITCODE -ne 0) {
        throw "Push failed at batch $BatchNumber. Stopping."
    }

    $CommittedBatches++
    $Percent = [math]::Round(($End / $Total) * 100, 1)
    Write-Host "Batch $BatchNumber pushed successfully. $Percent% complete." -ForegroundColor Green
}

Write-Host ""
Write-Host "ALL DONE! $Total files processed. $CommittedBatches batch commit(s) uploaded." -ForegroundColor Green
