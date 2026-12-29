"""Run the existing staged commit action once, under the catalogue worker lock."""
import os
import subprocess
import traceback

from boards.build.monitor import working as monitor


def sync(root, log):
    folder = root / "data_not_in_git/make_all"
    output = folder / "commit.log"
    command = [
        "powershell.exe", "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "Bypass",
        "-File", str(root / "action_commit_in_stages.ps1"),
        "-StopFile", str(folder / f"stop-{os.getpid()}"),
    ]
    log(f"Starting staged Git commits and pushes. Full output in {output}")
    with output.open("w", encoding="utf8") as stream, subprocess.Popen(
        command, cwd=root, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, encoding="utf8", errors="replace",
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    ) as process:
        for line in process.stdout:
            stream.write(line)
            if line.startswith(("Found ", "Processing ", "Batch ", "Pushing ", "ALL DONE!", "Nothing to commit")):
                stream.flush()
                log(line.strip())
    if process.returncode == 130:
        raise monitor.StopRequested
    if process.returncode:
        log(f"Git sync failed with exit code {process.returncode}. See {output}")
    else:
        log("Staged Git sync finished.")
    return process.returncode


def build_and_sync(root, build, log):
    log("This run will commit and push repository changes after the build, including on errors.")
    try:
        result = build()
    except monitor.StopRequested:
        raise
    except Exception:
        log(traceback.format_exc().rstrip())
        result = 1
    if result == 130:
        raise monitor.StopRequested
    log(f"Build finished with exit code {result}.")
    monitor.check_stop()
    return sync(root, log) or result
