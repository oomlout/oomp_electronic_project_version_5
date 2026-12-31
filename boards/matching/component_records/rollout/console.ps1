[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
& ".\.venv\Scripts\python.exe" -B -u -m boards.matching.component_records.rollout.working @args 2>&1 |
    ForEach-Object { [Console]::WriteLine($_.ToString()) }
exit $LASTEXITCODE
