param([Parameter(ValueFromRemainingArguments=$true)][string[]]$Options)
& (Join-Path $PSScriptRoot 'run_board_logged.ps1') full @Options
exit $LASTEXITCODE
