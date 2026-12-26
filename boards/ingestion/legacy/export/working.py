"""Export a tightly scoped, manifest-verified legacy schematic into scratch.

This helper does not publish MCP assets or change the saved original.  It
supports one flat Eeschema sheet with its same-name project and cache only.
"""
from collections import Counter
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
from tempfile import TemporaryDirectory
import xml.etree.ElementTree as ET

import yaml

from kicad_agents.kicad_cli import find_kicad_cli


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _path(root, name):
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ValueError(f"Unsafe manifest path: {name!r}")
    p = PurePosixPath(name)
    if p.is_absolute() or any(part in {"", ".", ".."} for part in name.split("/")):
        raise ValueError(f"Unsafe manifest path: {name!r}")
    current = root
    for part in p.parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f"Symlink in manifest path: {name!r}")
    if not current.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Escaping manifest path: {name!r}")
    return current


def _libraries(text):
    lookup = {}
    for block in re.findall(r"(?ms)^DEF[ \t]+.*?^ENDDEF[ \t]*\r?$", text):
        name = block.split()[1]
        aliases = {name, name.removeprefix("~")}
        for line in re.findall(r"(?m)^ALIAS[ \t]+(.+)$", block):
            aliases.update(line.split())
        pins = Counter(tuple(line.split()[1:3]) for line in block.splitlines() if line.startswith("X "))
        for alias in aliases:
            lookup.setdefault(alias, []).append((name, pins))
    return lookup


def _sheet(text, library):
    text = text.replace("\r\n", "\n").lstrip("\ufeff \n")
    if not text.startswith("EESchema Schematic File Version "):
        raise ValueError("Not a legacy Eeschema sheet")
    if re.search(r"(?m)^\$Sheet\s*$", text):
        raise ValueError("Child sheets are not supported")
    blocks = re.findall(r"(?ms)^\$Comp\n(.*?)^\$EndComp$", text)
    if not blocks or any(len(re.findall(r"(?m)^\$"+tag+r"$", text)) != len(blocks)
                         for tag in ("Comp", "EndComp")):
        raise ValueError("Incomplete symbol records")
    refs = {}
    for block in blocks:
        symbol = re.search(r"(?m)^L[ \t]+(\S+)[ \t]+(\S+)\s*$", block)
        ref = re.search(r'(?m)^F\s+0\s+"([^"]+)"', block)
        unit = re.search(r"(?m)^U\s+(\d+)\s+\S+\s+\S+\s*$", block)
        if not symbol or not ref or not unit or symbol[2] != ref[1]:
            raise ValueError("Incomplete or inconsistent symbol identity")
        names = library.get(symbol[1], [])
        if len(names) != 1:
            raise ValueError(f"Missing or ambiguous cached symbol: {symbol[1]}")
        if ref[1].startswith("#"):
            continue
        if unit[1] != "1" or ref[1] in refs:
            raise ValueError(f"Repeated or multi-unit reference: {ref[1]}")
        refs[ref[1]] = (symbol[1], names[0])
    return refs, len(blocks)


def inspect(original, *, expected_commit=None):
    """Validate all manifest bytes and return an immutable source snapshot.

    A supplied expected_commit ties the manifest to an independently saved
    receipt.  This function never fetches or modifies source files.
    """
    if Path(original).is_symlink():
        raise ValueError("Original source directory must not be a symlink")
    root = Path(original).resolve(strict=True)
    manifest_path = root / "source_manifest.yaml"
    if manifest_path.is_symlink():
        raise ValueError("Source manifest must not be a symlink")
    manifest_bytes = manifest_path.read_bytes()
    manifest = yaml.safe_load(manifest_bytes)
    if not isinstance(manifest, dict) or not isinstance(manifest.get("files"), list):
        raise ValueError("Invalid source manifest")
    commit = manifest.get("upstream_commit")
    if not isinstance(commit, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", commit):
        raise ValueError("Missing or invalid upstream commit")
    if expected_commit is not None and commit.lower() != str(expected_commit).lower():
        raise ValueError("Source manifest commit differs from receipt")
    rows, payloads = {}, {}
    for row in manifest["files"]:
        if not isinstance(row, dict):
            raise ValueError("Invalid manifest file record")
        name = row.get("path")
        path = _path(root, name)
        if name.casefold() in rows:
            raise ValueError(f"Duplicate manifest path: {name}")
        rows[name.casefold()] = row
        data = path.read_bytes()
        if not re.fullmatch(r"[0-9a-fA-F]{64}", str(row.get("sha256", ""))) or _sha(data) != row["sha256"].lower():
            raise ValueError(f"Source hash mismatch: {name}")
        payloads[name] = data
    roots = [r for r in manifest["files"] if r.get("role") == "root"]
    if len(roots) != 1 or not roots[0]["path"].lower().endswith(".sch"):
        raise ValueError("Expected exactly one legacy root sheet")
    name = roots[0]["path"]
    stem = name[:-4]
    project, cache = stem + ".pro", stem + "-cache.lib"
    if project not in payloads or cache not in payloads:
        raise ValueError("Missing same-name project or cache")
    library = _libraries(payloads[cache].decode("utf-8-sig"))
    refs, count = _sheet(payloads[name].decode("utf-8-sig"), library)
    if roots[0].get("symbol_records", count) != count or roots[0].get("sheet_references", 0) != 0:
        raise ValueError("Root inventory differs from manifest")
    files = {n: payloads[n] for n in (name, project, cache)}
    return dict(root=root, manifest_sha256=_sha(manifest_bytes), commit=commit,
                files=files, refs=refs, sheet=name, project=project, cache=cache)


def _check_xml(xml, refs, library):
    root = ET.fromstring(xml)
    if root.tag != "export" or len(root.findall("design/sheet")) != 1:
        raise ValueError("Expected one exported schematic sheet")
    comps = root.findall("components/comp")
    names = [c.get("ref") for c in comps]
    if len(names) != len(set(names)) or set(names) != set(refs):
        raise ValueError("Exported component references differ from source")
    parts = {}
    for part in root.findall("libparts/libpart"):
        key = (part.get("lib", ""), part.get("part", ""))
        if key in parts:
            raise ValueError("Duplicate exported library part")
        parts[key] = Counter((p.get("name", ""), p.get("num", "")) for p in part.findall("pins/pin"))
    for comp in comps:
        ref = comp.get("ref")
        source = comp.find("libsource")
        if source is None:
            raise ValueError(f"Missing exported symbol: {ref}")
        part_name = source.get("part", "")
        possibilities = library.get(part_name, [])
        if len(possibilities) != 1 or possibilities[0][0] != refs[ref][1][0]:
            raise ValueError(f"Exported symbol differs from cache: {ref}")
        key = (source.get("lib", ""), part_name)
        if key not in parts or parts[key] != refs[ref][1][1]:
            raise ValueError(f"Exported pin map differs from cache: {ref}")
    if root.find("nets") is None:
        raise ValueError("Exported netlist has no nets section")
    seen = set()
    for node in root.findall("nets/net/node"):
        ref, pin = node.get("ref"), node.get("pin")
        if ref not in refs or not pin or (ref, pin) in seen:
            raise ValueError("Unknown or repeated exported terminal")
        if not any(number == pin for _, number in refs[ref][1][1]):
            raise ValueError(f"Exported terminal absent from cache: {ref}.{pin}")
        seen.add((ref, pin))
    return root


def export(original, destination, *, expected_commit=None, cli=None, timeout=180):
    """Export validated originals to a new caller-provided scratch directory.

    Destination must not exist.  Results contain XML, PDF and a provenance
    receipt; schematic annotation and position extraction remain unavailable.
    """
    snap = inspect(original, expected_commit=expected_commit)
    dest = Path(destination).absolute()
    if dest.exists() or not dest.parent.is_dir():
        raise ValueError("Destination must be new and its parent must exist")
    if dest.resolve().is_relative_to(snap["root"]):
        raise ValueError("Destination must be outside original sources")
    program = str(find_kicad_cli(cli))
    with TemporaryDirectory(prefix="legacy-export-", dir=dest.parent) as temp:
        stage = Path(temp) / "input"
        stage.mkdir()
        for name, data in snap["files"].items():
            target = stage / PurePosixPath(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        source = stage / PurePosixPath(snap["sheet"])
        result = Path(temp) / "result"
        result.mkdir()
        for kind, filename, extra in (("netlist", "netlist.xml", ["--format", "kicadxml"]),
                                      ("pdf", "sheets.pdf", [])):
            output = result / filename
            try:
                done = subprocess.run([program, "sch", "export", kind, *extra, "-o", str(output), str(source)],
                                      cwd=source.parent, capture_output=True, timeout=timeout,
                                      creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except (OSError, subprocess.TimeoutExpired) as exc:
                raise ValueError(f"KiCad {kind} failed: {exc}") from exc
            if done.returncode or not output.is_file() or not output.stat().st_size:
                raise ValueError(f"KiCad {kind} failed or produced no output")
        xml = (result / "netlist.xml").read_bytes()
        lib = _libraries(snap["files"][snap["cache"]].decode("utf-8-sig"))
        parsed = _check_xml(xml, snap["refs"], lib)
        import pymupdf
        with pymupdf.open(result / "sheets.pdf") as pdf:
            if len(pdf) != 1 or pdf[0].rect.is_empty:
                raise ValueError("Expected one non-empty PDF sheet")
        after = inspect(original, expected_commit=expected_commit)
        if after["manifest_sha256"] != snap["manifest_sha256"] or after["files"] != snap["files"]:
            raise ValueError("Original sources changed during export")
        receipt = dict(source_type="legacy_eeschema", upstream_commit=snap["commit"],
                       receipt_commit_verified=expected_commit is not None,
                       manifest_sha256=snap["manifest_sha256"],
                       inputs={name: _sha(data) for name, data in snap["files"].items()},
                       exporter=parsed.findtext("design/tool", ""),
                       outputs={name: _sha((result / name).read_bytes()) for name in ("netlist.xml", "sheets.pdf")},
                       annotations_available=False, placements_available=False,
                       warning="Legacy annotations and component positions were not extracted; export does not verify PCB connectivity.")
        (result / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
        os.rename(result, dest)
    return receipt


def main(argv=None):
    """Export a pinned source into a new scratch directory and print its receipt."""
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", help="Directory containing source_manifest.yaml")
    parser.add_argument("destination", help="New scratch directory; it must not already exist")
    parser.add_argument("--expected-commit", required=True, help="Commit from the independent source receipt")
    parser.add_argument("--cli", help="Explicit KiCad CLI executable")
    parser.add_argument("--timeout", type=float, default=180, help="Seconds per KiCad export")
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    receipt = export(args.original, args.destination, expected_commit=args.expected_commit,
                     cli=args.cli, timeout=args.timeout)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
