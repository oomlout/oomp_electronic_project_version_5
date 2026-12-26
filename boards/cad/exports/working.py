"""Optional KiCad deliverables. Keep STEP and check reports with the CAD."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess

from boards.definitions.sources.working import checksum
from kicad_agents.kicad_cli import find_kicad_cli
from kicad_agents.work_queue import load_json, save_json, queue_lock


def run(*args):
    result = subprocess.run(list(map(str, args)), stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace", timeout=900,
                            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    if result.returncode:
        raise RuntimeError(f"KiCad export failed ({args[1:4]}): {result.stdout[-1500:]}")
    return result.stdout.strip()


def source_files(folder):
    for file in sorted(folder.rglob("*")):
        if file.is_file() and (file.suffix in (".kicad_pcb", ".kicad_sch", ".kicad_pro", ".kicad_dru",
                                               ".kicad_mod", ".kicad_sym", ".step", ".stp", ".wrl")
                               or file.name in ("sym-lib-table", "fp-lib-table")):
            if file.name not in ("bare.step", "interface.step") and "production" not in file.relative_to(folder).parts:
                yield file.relative_to(folder)


def draw(cli, source, publish, existing):
    pcb = source / "working.kicad_pcb"
    sch = source / "working.kicad_sch"
    cad = publish / "oomp"
    images = publish / "presentation/images"
    images.mkdir(parents=True)
    cad.mkdir()
    for name, options in (("bare", ["--board-only"]), ("interface", ["--include-pads"])):
        run(cli, "pcb", "export", "step", *options, "-o", cad / (name + ".step"), pcb)
    run(cli, "pcb", "drc", *(["--schematic-parity"] if sch.is_file() else []),
        "-o", cad / "working.kicad.drc", pcb)
    for name, side, rotation in [("pcb_front","top","0,0,0"), ("pcb_back","bottom","0,0,0"),
                                 ("pcb_isometric","top","330,0,345")]:
        filename = name + ".png"
        if "presentation/images/" + filename not in existing:
            run(cli, "pcb", "render", "--side", side, "--rotate", rotation, "--width", 1600,
                "--height", 1100, "-o", images / filename, pcb)
    if sch.is_file():
        run(cli, "sch", "erc", "-o", cad / "working.kicad.erc", sch)
        pages = source.parent / "pages"
        pages.mkdir()
        run(cli, "sch", "export", "svg", "-o", pages, sch)
        sheets = sorted(pages.glob("*.svg"), key=lambda p: (p.stem != "working",p.name))
        if not sheets:
            raise RuntimeError("KiCad did not produce schematic sheets")
        inkscape = shutil.which("inkscape.com") or shutil.which("inkscape")
        for i, sheet in enumerate(sheets, 1):
            name = "schematic" if i == 1 else f"schematic_{i:02}"
            svg = images / (name + ".svg")
            sheet.replace(svg)
            if inkscape:
                run(inkscape, svg, "--export-width=2000", "--export-filename=" + str(svg.with_suffix(".png")))


def export(board, force=False):
    from action_run_normalized_eagle import publish_outputs

    norm = board / "oomp_normalized"
    scratch = board / "data_not_in_git"
    scratch.mkdir(parents=True, exist_ok=True)
    with queue_lock(scratch):
        folder = next((norm / name for name in ("oomp","original_converted","original")
                       if (norm / name / "working.kicad_pcb").is_file()), None)
        if folder is None:
            raise FileNotFoundError("Convert the PCB before exporting KiCad views")
        cli = find_kicad_cli()
        version = run(cli, "version")
        files = list(source_files(folder))
        signature = sha256((folder.name + version + checksum(Path(__file__))).encode())
        for path in files:
            signature.update((path.as_posix() + checksum(folder / path)).encode())
        manifest = norm / "generated_exports.json"
        old = load_json(manifest, {})
        previous = old.get("files", {})
        if not force and old.get("signature") == signature.hexdigest() and previous and all(
                (norm / k).is_file() and checksum(norm / k) == v for k, v in previous.items()):
            return "current"
        with TemporaryDirectory(dir=scratch) as tmp:
            run_dir = Path(tmp)
            source = run_dir / "input"
            for path in files:
                (source / path).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(folder / path, source / path)
            publish = run_dir / "publish"
            existing = {p.relative_to(norm).as_posix() for p in (norm / "presentation/images").glob("pcb_*.png")
                        if p.stat().st_size} - previous.keys()
            draw(cli, source, publish, existing)
            outputs = {p.relative_to(publish).as_posix():checksum(p) for p in sorted(publish.rglob("*")) if p.is_file()}
            if any(v == sha256(b"").hexdigest() for v in outputs.values()):
                raise RuntimeError("Empty file in KiCad export")
            publish_outputs(board, run_dir, tuple(outputs))
            save_json(manifest, dict(signature=signature.hexdigest(), kicad=version, source=folder.name, files=outputs))
        return "ready"
