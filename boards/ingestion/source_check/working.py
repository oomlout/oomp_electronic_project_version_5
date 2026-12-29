"""Offline intake smoke check. Read original CAD only. No builds or queue writes."""
import argparse
import json
import re
from time import monotonic
from xml.etree import ElementTree as ET

from boards.definitions.working import identifier, read
from boards.definitions.sources.working import checked
from boards.ingestion.sources.working import verify
from kicad_agents.project_git_action import referenced_sheets
from project_config import ROOT


def inspect(root, board):
    if not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", board):
        raise ValueError("Expected one full project ID")
    folder = root / "config/part_details" / board
    source = folder / "original"
    for path in (folder / "working.yaml", source / "source_manifest.yaml"):
        if path.resolve() != path:
            raise ValueError("Redirected definition or manifest")
    meta = read(folder / "working.yaml")
    manifest = read(source / "source_manifest.yaml")
    revision = manifest["upstream_commit"]
    repo = meta["project_github_url"].rstrip("/").lower()
    if (identifier(meta) != board or not re.fullmatch("[0-9a-f]{40}", revision)
            or meta["project_git_ref"] != revision
            or not re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+", repo)
            or manifest["upstream_repository"].lower().rstrip("/").removesuffix(".git") != repo
            or manifest["upstream_design"] != meta["project_file_path"]):
        raise ValueError("Check project ID, repository, design path or commit")

    fmt = manifest["format"]
    files = [entry["path"] for entry in manifest["files"]]
    if (meta["source"]["format"] != fmt or meta["source"]["folder"] != "original"
            or sorted(meta["source"]["files"]) != sorted(files)
            or len(set(p.casefold() for p in files)) != len(files)):
        raise ValueError("Definition and manifest file lists or formats disagree")
    for name in files:
        path = checked(source, name)
        if path.resolve() != path or path.relative_to(source).as_posix() != name or ":" in name or "\\" in name:
            raise ValueError("Unsafe source path " + name)
    verify(source, manifest)

    def required(name):
        if name not in files:
            raise ValueError("Missing manifest entry " + name)
        payload = (source / name).read_bytes()
        if not payload.strip() or payload.startswith(b"version https://git-lfs.github.com/spec/"):
            raise ValueError("Empty CAD or Git LFS pointer " + name)
        return payload

    if fmt == "eagle":
        for suffix, tag in (("brd", "board"), ("sch", "schematic")):
            doc = ET.fromstring(required("working." + suffix))
            if doc.tag != "eagle" or doc.find("drawing/" + tag) is None:
                raise ValueError("Expected Eagle " + tag)
    elif fmt == "kicad":
        pcb = required("working.kicad_pcb").decode("utf-8-sig")
        if not re.match(r"\s*\(kicad_pcb\s", pcb) or not pcb.rstrip().endswith(")"):
            raise ValueError("Check KiCad PCB envelope")
        if manifest.get("legacy_sheet"):
            legacy = required("working.sch")
            if not legacy.startswith(b"EESchema Schematic File Version"):
                raise ValueError("Check legacy schematic")
            if re.search(rb"(?m)^\$Sheet\s*$", legacy):
                raise ValueError("Review legacy child sheets")
            required("working.pro")
            if manifest.get('symbol_recovery'):
                from boards.ingestion.legacy_recovery.production.library import verified
                verified(folder,manifest)
            elif not required("working-cache.lib").startswith(b"EESchema-LIBRARY Version"):
                raise ValueError("Check legacy symbol cache")
        else:
            sheet = source / "working.kicad_sch"
            required(sheet.name)
            if sheet.with_suffix(".kicad_pro").exists():
                if not isinstance(json.loads(required("working.kicad_pro")), dict):
                    raise ValueError("Check KiCad project file")
            for path in [sheet, *referenced_sheets(sheet)]:
                name = path.relative_to(source).as_posix()
                if not re.match(rb"\s*\(kicad_sch\s", required(name).removeprefix(b"\xef\xbb\xbf")):
                    raise ValueError("Check KiCad sheet " + name)
    else:
        raise ValueError("Unsupported CAD format")
    return dict(repository=repo, revision=revision, format=fmt, files=len(files),
                bytes=sum((source / name).stat().st_size for name in files))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--staged", action="store_true", help="Use the isolated next_catalogue definitions")
    parser.add_argument("ids", nargs="+", help="Full project IDs")
    args = parser.parse_args(argv)
    root = ROOT / "data_not_in_git/next_catalogue" if args.staged else ROOT
    failed = False
    for board in dict.fromkeys(args.ids):
        start = monotonic()
        try:
            result = dict(status="check_passed", **inspect(root, board))
        except Exception as exc:
            failed = True
            result = dict(status="needs_review", reason=f"{type(exc).__name__} {exc}")
        print(json.dumps(dict(id=board, staged=args.staged, seconds=round(monotonic()-start, 3),
                              **result)), flush=True)
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
