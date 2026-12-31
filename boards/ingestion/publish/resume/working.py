"""Read-only checks for restarting a full build from its local workbook."""
from hashlib import sha256
import json

from boards.definitions.sources.working import checked, checksum
from boards.ingestion.audit.working import full_outputs


REQUIRED = {
    "original_converted": {"working.kicad_pcb"},
    "oomp": {"matches.json", "working.kicad_pcb", "production/bom_jlc.csv",
             "production/cpl_jlc.csv", "production/gerbers_jlc.zip"},
    "presentation": {"board_explorer.html", "ibom.html", "coverage.json", "images/pcb_studio.png",
                     "images/pcb_front.png", "images/pcb_back.png", "images/pcb_isometric.png"},
}


def recorded_inputs(base):
    from boards.definitions.working import read
    manifest = read(base/"original/source_manifest.yaml")
    inputs = dict(format=manifest["format"], files={e["path"]:e["sha256"] for e in manifest["files"]})
    if manifest.get("eagle_via_array"):
        from boards.ingestion.eagle.working import via_array
        array = via_array((base/"original/working.brd").read_bytes())
        if (manifest["format"] != "eagle" or array != manifest["eagle_via_array"]
                or array["sha256"] != inputs["files"].get("working.brd")
                or (base/"original/working.sch").exists()):
            raise ValueError("Reviewed Eagle board-only source has changed")
        inputs["eagle_via_array"] = array
    return inputs


def current_publication(base, published):
    if published.get("conversion_inputs") != recorded_inputs(base):
        return False
    for folder, required in REQUIRED.items():
        hashes = published.get(folder, {})
        if not required.issubset(hashes):
            return False
        for relative, digest in hashes.items():
            file = checked(base/folder, relative)
            if not file.is_file() or checksum(file) != digest:
                return False
    coverage = json.loads((base/"presentation/coverage.json").read_bytes())
    return coverage.get("board_sha256") == published["original_converted"]["working.kicad_pcb"]


def current_exports(base):
    from pathlib import Path
    from boards.cad.exports import working as exports
    record = json.loads((base/"generated_exports.json").read_bytes())
    if record["source"] != "oomp":
        return False
    folder = base/"oomp"
    # Match the exporter signature without launching KiCad. The workbook stages
    # also fingerprint the executable itself.
    signature = sha256((folder.name + record["kicad"] + checksum(Path(exports.__file__))).encode())
    for path in exports.source_files(folder):
        signature.update((path.as_posix() + checksum(folder/path)).encode())
    return signature.hexdigest() == record["signature"]


def full_inputs(work, files):
    """Fingerprint the surviving full-build dependencies after temporary files go away.

    current_publication checks every normalized CAD and presentation output separately.
    """
    from action_run_normalized_eagle import WorkbookStages, ensure_components
    stages = WorkbookStages(work.parent/'cache', ensure_components(), regenerate_pngs=True)
    graph = stages.make(["docs", "images", "ibom", "production", "blender"])
    return {name:stages.inputs(name,work,files) for name in graph}


def current_workbook(board):
    from action_run_normalized_eagle import (FileHashes, WorkbookStages, load_json, match_is_current,
                                             matched_analysis, ensure_components)
    files = FileHashes()
    if not match_is_current(board, files):
        return False
    base = board/"oomp_normalized"
    analysis = matched_analysis(board, base/"original_converted", load_json(base/"oomp/matches.json"),
                                with_coverage=True, files=files)
    work = analysis.parents[2]
    cache = work.parent/"cache"
    checkpoint = load_json(work.parent/"checkpoint.json")
    if checkpoint is not None:
        return bool(checkpoint.get("full_inputs")) and checkpoint["full_inputs"] == full_inputs(work,files)
    jobs = load_json(cache/work.name/"jobs.json", {})
    stages = WorkbookStages(cache, ensure_components(), regenerate_pngs=True)
    graph = stages.make(["docs", "images", "ibom", "production", "blender"])
    return all(jobs.get(name, {}).get("inputs") == stages.inputs(name, work, files) for name in graph)


def full_current(board):
    base = board/"oomp_normalized"
    published = json.loads((board/"data_not_in_git/published_sha256.json").read_bytes())
    if not current_publication(base, published) or not current_exports(base) or not current_workbook(board):
        return False
    full_outputs(base, (base/"oomp/working.kicad_sch").is_file())
    return True


def ready_for_exports(board, record):
    """An interrupted first export can leave an intact, current production build."""
    from boards.definitions.working import read
    from boards.ingestion.sources.working import verify
    base = board / "oomp_normalized"
    if not (base/"presentation/images/pcb_studio.png").is_file():
        return False
    if (base/"generated_exports.json").exists():
        return False
    source = base / "original"
    manifest = read(source/"source_manifest.yaml")
    definition = board.parents[1]/"config/part_details"/board.name/"original/source_manifest.yaml"
    if read(definition) != manifest:
        return False
    verify(source, manifest)
    for path in (board/"working.yaml", board.parents[1]/"parts_source"/board.name/"working.yaml"):
        materialized = read(path)
        if any(k not in materialized or materialized[k] != val for k,val in record.items()):
            return False
    saved = json.loads((board/"data_not_in_git/published_sha256.json").read_bytes())
    if checksum(board/"README.md") != saved.get("README.md"):
        return False
    return current_publication(base, saved) and current_workbook(board)
