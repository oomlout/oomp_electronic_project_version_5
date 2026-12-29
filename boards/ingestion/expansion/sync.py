"""Sync the live checkout once per 250 verified new boards, never a staging tree."""
import json
from pathlib import Path
import subprocess
from boards.functional_blocks.catalogue.ledger.working import put
from kicad_agents.work_queue import queue_lock

INTERVAL = 250
SCRIPT = "action_commit_in_stages.ps1"


def busy(root):
    # Process inspection catches the watcher, manual invocations and earlier sessions.
    query = """$ErrorActionPreference='Stop'
    $running = Get-CimInstance Win32_Process | Where-Object {
        $_.ProcessId -ne $PID -and (
            ($_.Name -in 'pwsh.exe','powershell.exe' -and $_.CommandLine -match 'action_commit_in_stages\\.ps1') -or
            ($_.Name -eq 'git.exe' -and $_.CommandLine -match '\\s(push|commit)(\\s|$)')
        )
    }
    if ($running) { 'busy' } else { 'idle' }"""
    check = subprocess.run(["powershell.exe","-NoProfile","-NonInteractive","-Command",query],
        cwd=root, capture_output=True, text=True, timeout=45, creationflags=subprocess.CREATE_NO_WINDOW)
    return check.returncode != 0 or check.stdout.strip() != "idle" or (root/".git/index.lock").exists()


def launch(root):
    startup = subprocess.STARTUPINFO()
    startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow = 1  # SW_SHOWNORMAL, even under the bundled pythonw interpreter
    return subprocess.run(["powershell.exe","-NoProfile","-ExecutionPolicy","Bypass","-File",str(root/SCRIPT)],
                          cwd=root, creationflags=subprocess.CREATE_NEW_CONSOLE, startupinfo=startup).returncode


def trigger(root, progress, records, *, check=busy, run=launch):
    finished = {r["id"] for r in records if r["status"]=="complete" and r.get("integrated") and r.get("verified")}
    threshold = len(finished)//INTERVAL*INTERVAL
    if not threshold:
        return "below threshold"
    root = Path(root).resolve()
    if not (root/".git").exists() or not (root/SCRIPT).is_file():
        return "waiting for live integration"
    receipt = progress/"sync.json"
    with queue_lock(progress/"sync",wait=True):
        prior = json.loads(receipt.read_bytes()) if receipt.exists() else {}
        if threshold <= prior.get("through",0):
            return "already synced"
        for board in finished:
            if not (root/"parts"/board/"oomp_normalized/oomp/validation.json").is_file():
                raise ValueError("Missing integrated output "+board)
        if check(root):
            return "deferred while sync busy"
        print(f"Opening visible PowerShell for {threshold} completed boards",flush=True)
        code=run(root)
        if code:
            raise RuntimeError(f"Staged sync exited {code}. Milestone remains pending.")
        put(receipt,dict(through=threshold,ids=sorted(finished)))
        return "synced"

