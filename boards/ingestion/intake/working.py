"""Serially supervise one-repository importer invocations and both required checks."""
from argparse import ArgumentParser
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import subprocess
import sys
from uuid import uuid4

from boards.ingestion.status.working import ROOT, STATE
from kicad_agents.work_queue import queue_lock

CHECKS = (
    ["-m","pytest","kicad_agents/tests/test_project_import_agent.py","-q"],
    ["-m","pytest","kicad_agents/tests/test_agents.py","-q","-k",
     "project_data_declares_one_current_version_per_board"],
)


def record(packet, stage, **details):
    row = dict(stage=stage, packet_root=str(packet), timestamp=datetime.now(timezone.utc).isoformat(),
               supervisor=os.getpid(), **details)
    line = json.dumps(row, ensure_ascii=False)
    with (STATE / "imports.jsonl").open("a", encoding="utf8") as stream:
        print(line, file=stream)
    print(line, flush=True)


def invoke(arguments):
    return subprocess.run([sys.executable, *arguments], cwd=ROOT,
                          env=dict(os.environ, PYTHONUTF8="1"),
                          capture_output=True, encoding="utf-8", errors="replace")


def run_once():
    packet = STATE / "serialized_imports" / uuid4().hex
    record(packet, "started")
    result = invoke(["-m", "kicad_agents.project_import_agent", "run", "--run-root", str(packet)])
    if result.returncode and result.stderr.strip().endswith(
            "RuntimeError: No unimported TODO repositories remain in the queue"):
        record(packet, "exhausted")
        return None
    record(packet, "finished", exit_code=result.returncode, stdout=result.stdout, stderr=result.stderr)
    if result.returncode:
        return result.returncode
    files = list(packet.glob("*/result.yaml"))
    if len(files) != 1:
        record(packet, "error", exit_code=1, stderr="Expected one completed result packet")
        return 1
    for arguments in CHECKS:
        check = invoke(arguments)
        record(packet, "check", arguments=arguments, exit_code=check.returncode,
               stdout=check.stdout, stderr=check.stderr)
        if check.returncode:
            return check.returncode
    return 0


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--once",action="store_true")
    args = parser.parse_args()
    with queue_lock(STATE / "intake_worker"):
        while not (STATE / "stop_imports").exists():
            result = run_once()
            if args.once or result != 0:
                return result or 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
