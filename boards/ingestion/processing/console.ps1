# KiCad's virtual environment can start pythonw with no attached console.
# Give it a pipe and forward each line immediately, retaining the exit code.
[Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
& ".\.venv\Scripts\python.exe" -B -u -m boards.ingestion.processing.working @args 2>&1 |
    ForEach-Object { [Console]::WriteLine($_.ToString()) }
exit $LASTEXITCODE
