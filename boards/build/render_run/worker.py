"""Render one board at a time. Only a validated studio PNG can leave the workspace."""
import errno
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import time

from component_library import available
from project_config import COMPONENT_CHECKOUT
from kicad_agents import kicad_processing_agent as processing
from kicad_agents.kicad_cli import find_kicad_cli
from kicad_agents.oomp_assembly import blender_executable, export_assembly, file_hash, library_roots, run_checked
from kicad_agents.work_queue import save_json
from .working import ROOT, DEVICES, IMAGE, MATCHES, PCB, STUDIO, board_path, check_png, log

BLENDER_ARGS = ["--background", "--factory-startup", "--disable-autoexec", "--python-exit-code", "1"]


def check_tools():
    missing = []
    if not available(COMPONENT_CHECKOUT):
        missing.append("Provide oomp_electronic_version_5 beside the project or an existing component_catalog")
    cli = find_kicad_cli()
    if not shutil.which(cli):
        missing.append("Install KiCad or set KICAD_CLI")
    if not any(path.is_dir() for path in library_roots()):
        log.warning("No KiCad 3D library found. Install models or set OOMP_KICAD_3DMODEL_DIR.")
    try:
        blender = blender_executable()
        if not shutil.which(blender):
            missing.append(f"Check BLENDER_CLI ({blender})")
    except FileNotFoundError as exc:
        missing.append(str(exc))
    if missing:
        raise FileNotFoundError("\n".join(missing))
    log.info("KiCad %s | Blender %s | Electronics %s", cli, blender, COMPONENT_CHECKOUT)
    return blender


def preflight(requested):
    if requested not in DEVICES:
        raise ValueError("Invalid Cycles backend")
    blender = check_tools()
    result = run_checked([blender, *BLENDER_ARGS, "--python", str(Path(__file__).with_name("devices.py")),
                          "--", requested], 180)
    for line in result.splitlines():
        if line.startswith("OOMP_DEVICE "):
            log.info("Cycles %s", line.split(" ", 1)[1])
            return line.split()[1]
    raise RuntimeError("Blender did not report a Cycles device")


def prepare(board, job, work):
    """Rebuild just the PCB portion of the workbook using published decisions."""
    data = work / "data"
    data.mkdir()
    pcb = data / "kicad_file.kicad_pcb"
    shutil.copyfile(board / PCB, pcb)
    report = data / "matches.json"
    shutil.copyfile(board / MATCHES, report)
    matches = json.loads(report.read_bytes())
    if (file_hash(pcb) != job["pcb"] or file_hash(report) != job["matches"]
            or matches.get("pcb_sha256") != job["pcb"]):
        raise ValueError("PCB or matches changed since discovery")
    root = processing.load(pcb)
    if processing.tag(root) != "kicad_pcb":
        raise ValueError("Invalid PCB")
    footprints = [processing._footprint_record(node, pcb, work) for node in processing.board_footprints(root)]
    components = processing._build_components([], [{"footprints": footprints}])
    for component in components:
        component["oomp"] = matches["references"][component["reference"]]
    save_json(data / "generated_data/project.json", {"components": components})


def render(work, device):
    log.info("Exporting the assembly with KiCad")
    export_assembly(work, COMPONENT_CHECKOUT / "parts", work / "cache")
    output = work / "pcb_studio.png"
    preset = json.loads(STUDIO.read_bytes())
    log.info("Rendering the studio PNG with Cycles %s", device)
    run_checked([blender_executable(), *BLENDER_ARGS, "--python", str(ROOT / "kicad_agents/blender_studio.py"),
                 "--", str(work / "cache/assembly.glb"), str(STUDIO), str(output),
                 "--cycles-device", device], 1800)
    return output, (preset["width"], preset["height"])


def copy_across_volumes(output, target, previous, digest):
    """A share cannot rename from C:. Open only the destination, never a repo scratch file."""
    payload = output.read_bytes()
    if previous is None:
        stream = target.open("xb")
        try:
            with stream:
                stream.write(payload)
            if file_hash(target) != digest:
                raise OSError("Transfer checksum mismatch")
        except BaseException:
            target.unlink(missing_ok=True)
            raise
        return

    with target.open("r+b", buffering=0) as stream:
        original = stream.read()
        if os.fstat(stream.fileno()).st_nlink > 1 or hashlib.sha256(original).hexdigest() != previous:
            raise ValueError("Refusing to overwrite a linked or changed destination")
        try:
            stream.seek(0)
            stream.write(payload)
            stream.truncate()
            stream.seek(0)
            if stream.read() != payload:
                raise OSError("Transfer checksum mismatch")
        except BaseException:
            stream.seek(0)
            stream.write(original)
            stream.truncate()
            raise


def publish(job, output):
    board = board_path(job["id"])
    target = board / IMAGE
    if file_hash(board / PCB) != job["pcb"] or file_hash(board / MATCHES) != job["matches"]:
        raise ValueError("Inputs changed during render. Rerun discovery.")
    before = file_hash(target) if target.exists() else None
    if before != job["previous"]:
        raise ValueError("Destination changed during render. Keeping the other image.")
    digest = file_hash(output)
    if digest == before:
        return "unchanged", digest
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        output.replace(target)
    except OSError as exc:
        if exc.errno != errno.EXDEV and getattr(exc, "winerror", None) != 17:
            raise
        copy_across_volumes(output, target, before, digest)
    return "rendered", digest


def run(folder, queue):
    if queue["repository"] != str(ROOT):
        raise ValueError("Queue belongs to a different project checkout")
    device = preflight(queue["device"])
    jobs = queue["jobs"]
    failed = 0
    for number, job in enumerate(jobs, 1):
        key = job["id"]
        start = time.monotonic()
        result = dict(id=key, device=device, pcb=job["pcb"], matches=job["matches"])
        log.info("[%d/%d] %s | %s", number, len(jobs), key, job["reason"])
        try:
            with tempfile.TemporaryDirectory(prefix="board-", dir=folder) as tmp:
                work = Path(tmp)
                prepare(board_path(key), job, work)
                output, size = render(work, device)
                check_png(output, size)
                result["placements"] = json.loads((work / "data/blender/coverage.json").read_bytes())["counts"]
                result["status"], result["sha256"] = publish(job, output)
        except Exception as exc:
            failed += 1
            result.update(status="failed", error=str(exc))
            log.exception("Failed %s", key)
        result["seconds"] = round(time.monotonic() - start, 2)
        log.info("%s in %.2fs", result["status"], result["seconds"])
        with (folder / "results.jsonl").open("a", encoding="utf-8") as stream:
            print(json.dumps(result), file=stream)
    log.info("Finished %d | failed %d | blocked %d", len(jobs) - failed, failed, len(queue["blocked"]))
    return int(bool(failed or queue["blocked"]))
