"""Roboclick action for headless InteractiveHtmlBom generation."""

import argparse
import importlib.util
import json
import os
import re
import tempfile
from functools import lru_cache
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
INTERACTIVE_HTML_BOM_SCRIPT = (
    REPOSITORY_ROOT
    / "tools"
    / "interactive_html_bom"
    / "InteractiveHtmlBom"
    / "generate_interactive_bom.py"
)


def _run_error_log_path():
    return REPOSITORY_ROOT / "report" / "errors_during_run.txt"


def _candidate_python_executables():
    candidates = []
    configured_python = os.environ.get("KICAD_PYTHON", "").strip()
    if configured_python != "":
        candidates.append(Path(configured_python))

    from kicad_agents.kicad_cli import installation_directories
    for version_directory in installation_directories():
        for executable_name in ["python.exe", "python3.exe"]:
            candidates.append(version_directory / "bin" / executable_name)

    if importlib.util.find_spec("pcbnew") is not None:
        candidates.append(Path(sys.executable))

    unique_candidates = []
    for candidate in candidates:
        candidate_resolved = candidate.resolve()
        if candidate_resolved not in unique_candidates:
            unique_candidates.append(candidate_resolved)
    return unique_candidates


@lru_cache(maxsize=16)
def _binding_version(executable, modified):
    probe = "import pcbnew; print(pcbnew.Version(), getattr(pcbnew, 'SEXPR_BOARD_FILE_VERSION', 0))"
    try:
        run = subprocess.run([str(executable), '-c', probe],
                             creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                             capture_output=True, text=True, timeout=30)
        if run.returncode == 0:
            version, board_format = run.stdout.strip().splitlines()[-1].rsplit(' ', 1)
            return '.'.join(version.split('.')[:2]), int(board_format)
    except (OSError, ValueError, IndexError, subprocess.TimeoutExpired):
        pass
    return None


def pcbnew_runtime():
    for path in _candidate_python_executables():
        if path.is_file():
            version = _binding_version(path, path.stat().st_mtime_ns)
            if version:
                return path, *version
    return None


def _compatible_board(pcb_file, temporary, target, supported_format, cli):
    with pcb_file.open('rb') as stream:
        header = re.search(rb'\(version\s+(\d+)\)', stream.read(2048))
    if not header or not supported_format or int(header[1]) <= supported_format:
        return pcb_file
    from kicad_agents.kicad_cli import find_kicad_cli
    converted = temporary/pcb_file.name
    command = [find_kicad_cli(cli), 'pcb', 'downgrade', '--target', target,
               '--output', str(converted), str(pcb_file)]
    run = subprocess.run(command,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                         capture_output=True, text=True, timeout=300)
    if run.returncode or not converted.is_file():
        raise RuntimeError(f'KiCad could not export an iBOM copy for {target}: {run.stderr or run.stdout}')
    return converted


def _write_status(output_directory, status, message, command=None):
    output_directory.mkdir(parents=True, exist_ok=True)
    status_data = {
        "generated_by": "kicad_agents.interactive_html_bom_action",
        "status": status,
        "message": message,
        "output": "ibom.html",
    }
    if command is not None:
        status_data["command"] = [str(value) for value in command]
    status_path = output_directory / "generation_status.yaml"
    status_path.write_text(
        yaml.safe_dump(status_data, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )
    return status_path


def _write_run_error(stage, message, command=None):
    run_error_log = _run_error_log_path()
    run_error_log.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).isoformat()
    entry = [
        f"[{timestamp}] {stage}",
        f"Message: {message}",
    ]
    if command is not None:
        entry.append(f"Command: {' '.join(str(value) for value in command)}")
    entry.append("")
    with run_error_log.open("a", encoding="utf-8") as handle:
        handle.write("\n".join(entry))


def generate_interactive_html_bom(details):
    part_directory = Path(details["directory"]).resolve()
    data_directory = part_directory / "data"
    pcb_file = data_directory / "kicad_file.kicad_pcb"
    output_directory = data_directory / "interactivehtmlbom"
    output_file = output_directory / "ibom.html"
    record_run_errors = details.get("record_run_errors", True)

    if not pcb_file.is_file():
        message = f"KiCad PCB file is missing: {pcb_file}"
        if record_run_errors:
            _write_run_error("interactive_html_bom_action", message)
        _write_status(output_directory, "failed", message)
        print(message)
        return None
    if not INTERACTIVE_HTML_BOM_SCRIPT.is_file():
        message = (
            "InteractiveHtmlBom is not set up. Expected "
            f"{INTERACTIVE_HTML_BOM_SCRIPT}"
        )
        if record_run_errors:
            _write_run_error("interactive_html_bom_action", message)
        _write_status(output_directory, "failed", message)
        print(message)
        return None

    runtime = pcbnew_runtime()
    if runtime is None:
        message = (
            "InteractiveHtmlBom requires KiCad's bundled Python with the pcbnew module. "
            "Install KiCad or set KICAD_PYTHON to that python.exe, then rerun this action."
        )
        if record_run_errors:
            _write_run_error("interactive_html_bom_action", message)
        _write_status(output_directory, "waiting_for_kicad_python", message)
        print(message)
        return None

    output_directory.mkdir(parents=True, exist_ok=True)
    python_executable, target, board_format = runtime
    command = None
    try:
        with tempfile.TemporaryDirectory(dir=output_directory) as directory:
            temporary = Path(directory)
            source = _compatible_board(pcb_file, temporary, target, board_format, details.get('project_kicad_cli'))
            # pcbnew sends missing-font warnings to modal wx dialogs by default.
            # Preserve the diagnostics on stderr so an unattended build can finish.
            launcher = """import runpy,sys
sys.argv.pop(0)
try:
    import wx
except ImportError:
    pass
else:
    sink=wx.LogStderr()
    previous=wx.Log.SetActiveTarget(sink)
runpy.run_path(sys.argv[0],run_name='__main__')"""
            command = [str(python_executable), "-c", launcher, str(INTERACTIVE_HTML_BOM_SCRIPT), "--no-browser",
                       "--dest-dir", str(temporary), "--name-format", "ibom", str(source)]
            completed = subprocess.run(command,
                                       creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
                                       cwd=data_directory,
                env={**os.environ, "INTERACTIVE_HTML_BOM_NO_DISPLAY": "1", "INTERACTIVE_HTML_BOM_CLI_MODE": "1"},
                capture_output=True, text=True, timeout=1100)
            result = temporary/"ibom.html"
            if completed.returncode or not result.is_file() or not result.stat().st_size:
                raise RuntimeError(completed.stderr.strip() or completed.stdout.strip() or "InteractiveHtmlBom produced no HTML")
            for warning in dict.fromkeys(completed.stderr.splitlines()):
                if warning.strip() and not warning.startswith("Adding duplicate image handler"):
                    print("InteractiveHtmlBom:",warning,flush=True)
            result.replace(output_file)
            message = "InteractiveHtmlBom generated successfully."
            if source != pcb_file:
                message += f" KiCad exported a temporary {target} copy for the Python bindings."
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        _write_status(output_directory, "failed", str(error), command=command)
        if record_run_errors:
            _write_run_error("interactive_html_bom_action", str(error), command=command)
        return None

    _write_status(output_directory, "generated", message)
    print(f"InteractiveHtmlBom: {output_file}")
    return output_file


def main():
    parser = argparse.ArgumentParser(description="Generate InteractiveHtmlBom for one OOMP project part.")
    parser.add_argument("--kwargs", required=True, help="JSON action details supplied by Roboclick")
    arguments = parser.parse_args()
    generate_interactive_html_bom(json.loads(arguments.kwargs))


if __name__ == "__main__":
    main()
