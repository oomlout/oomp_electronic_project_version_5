"""Export the normalized schematic in a disposable KiCad project."""
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

from kicad_agents.kicad_cli import find_kicad_cli
from mcp_server.storage.working import checked, digest, encode

ROOT_SHEET = "working.kicad_sch"


def directory(base):
    for name in ("original_converted", "original", "oomp"):
        path = checked(base, name, ROOT_SHEET)
        if path.is_file():
            return path.parent
    return None


def inputs(base):
    folder = directory(base)
    if not folder:
        return None, {}
    files = {}
    for p in sorted(folder.rglob("*.kicad_sch")):
        name = p.relative_to(folder).as_posix()
        files[name] = checked(folder, name).read_bytes()
    project = checked(folder, "working.kicad_pro")
    if project.is_file():
        files[project.name] = project.read_bytes()
    return folder.name, files


def fingerprint(folder, files):
    return digest(encode([folder, {name:digest(data) for name,data in sorted(files.items())}]))


def validate(files):
    def local(name):
        if name.replace("\\","/").removeprefix("./") not in files:
            raise ValueError(f"Missing or external child sheet {name!r}")

    if "working.kicad_pro" in files:
        pro = json.loads(files["working.kicad_pro"])
        for sheet in pro.get("schematic",{}).get("top_level_sheets",[]) or []:
            local(sheet["filename"])
    for name, data in files.items():
        if not name.endswith(".kicad_sch"):
            continue
        for child in re.findall(rb'\(property\s+"Sheet\s*file"\s+"([^"]*)"',data,re.I):
            local((Path(name).parent/child.decode()).as_posix())


def export(files):
    validate(files)
    with TemporaryDirectory() as work:
        root = Path(work)
        for name, data in files.items():
            target = checked(root,name)
            target.parent.mkdir(exist_ok=True,parents=True)
            target.write_bytes(data)
        cli = str(find_kicad_cli())

        def run(kind, output, *args):
            cmd = [cli, "sch", "export", kind, *args, "-o", str(root/output), str(root/ROOT_SHEET)]
            try:
                proc = subprocess.run(cmd,cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                    timeout=180,creationflags=getattr(subprocess,"CREATE_NO_WINDOW",0))
            except FileNotFoundError as exc:
                raise ValueError("Install KiCad CLI or set KICAD_CLI for schematic generation") from exc
            except subprocess.TimeoutExpired as exc:
                raise ValueError(f"KiCad {kind} timed out after 180 seconds") from exc
            if proc.returncode or not (root/output).is_file():
                raise ValueError(f"KiCad {kind} failed. "+proc.stdout.decode(errors="replace")[-450:])
            return (root/output).read_bytes()

        return (run("netlist","netlist.xml","--format","kicadxml"),
                run("pdf","sheets.pdf","--exclude-pdf-metadata","--exclude-pdf-property-popups"))
