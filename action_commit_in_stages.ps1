
param(
    [int]$BatchSize = 10000,
    [string]$Remote = "origin",
    [string]$StopFile = "",
    [string]$BoardList = ""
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

# An explicit list is the local board processor's narrow mode. Preserve the
# default repository-wide behaviour for existing callers.
if ($BoardList) {
    if ($Branch -ne 'main' -or $Remote -ne 'origin') {
        throw "Board processing expects origin/main."
    }
    $Boards = @(Get-Content -LiteralPath $BoardList -Encoding UTF8)
    if (!$Boards.Count -or $Boards.Count -gt 100) { throw "Invalid sync batch size." }
    $Selected = @{}
    foreach ($Board in $Boards) {
        if ($Board -cnotmatch '^oomp_project_github_[a-z0-9_]+$') { throw "Invalid board ID." }
        $Selected[$Board] = $true
    }
    Write-Host "Scoped sync of $($Boards.Count) boards and the matching index."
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
    # Bound the command line on Windows and avoid enumerating all the other
    # boards for each milestone. Keep the path allowlist below as a second check.
    $Groups = 1
    if ($BoardList) { $Groups = [math]::Ceiling($Boards.Count / 25) }
    $Changes = for ($Group = 0; $Group -lt $Groups; $Group++) {
        $Paths = @()
        if ($BoardList) {
            if ($Group -eq 0) { $Paths += 'report/matching_coverage.md' }
            foreach ($Id in ($Boards | Select-Object -Skip ($Group * 25) -First 25)) {
                $Paths += "config/part_details/$Id/"
                $Paths += "parts/$Id/"
            }
        }
        git ls-files --modified --deleted --others --exclude-standard -z -- @Paths
        if ($LASTEXITCODE -ne 0) { throw "Failed to list changed files." }
        git diff --cached --no-renames --name-only -z -- @Paths
        if ($LASTEXITCODE -ne 0) { throw "Failed to list staged files." }
    }
}
finally {
    [Console]::OutputEncoding = $PreviousEncoding
}

$Files = @($Changes -split "`0" | Where-Object { $_ -ne "" } | Sort-Object -Unique)
if ($BoardList) {
    $Files = @($Files | Where-Object {
        $_ -eq 'report/matching_coverage.md' -or
        ($_ -cmatch '^(?:config/part_details/(oomp_project_github_[a-z0-9_]+)/(?:working\.yaml$|original/)|parts/(oomp_project_github_[a-z0-9_]+)/(?:working\.yaml$|README(?:_AI)?\.md$|oomp_normalized/))' -and
            $Selected.ContainsKey("$($Matches[1])$($Matches[2])"))
    })
}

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
if (!$BoardList) {
    git reset
    if ($LASTEXITCODE -ne 0) {
        throw "Failed to reset index before batch processing."
    }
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
        if ($BoardList) {
            Test-BatchStop
            git commit --only --pathspec-from-file="$TempFile" --pathspec-file-nul -m "Process boards - batch $BatchNumber of $TotalBatches"
            if ($LASTEXITCODE -ne 0) { throw "Scoped commit failed in batch $BatchNumber." }
            Test-BatchStop
            git push $Remote $Branch
            if ($LASTEXITCODE -ne 0) { throw "Scoped push failed in batch $BatchNumber." }
            $CommittedBatches++
            continue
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
