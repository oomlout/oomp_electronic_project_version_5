"""Audit published manufacturing assets and report unresolved engineering findings."""
import argparse
from collections import Counter
import csv
import json
import re
from zipfile import ZipFile

from PIL import Image
from boards.definitions.sources.working import checked, checksum
from boards.definitions.working import definition_path, read, identifier
from project_config import ROOT


def read_checks(drc, erc=None):
    summary = {}
    for name, phrase in (("violations","DRC violations"),("unconnected","unconnected pads"),
                         ("footprint_errors","Footprint errors")):
        match = re.search(r"\*\* Found (\d+) " + phrase,drc,re.I)
        if match:
            summary[name] = int(match[1])
    if "violations" not in summary or "unconnected" not in summary or "End of Report" not in drc:
        raise ValueError("Incomplete DRC report")
    main = re.split(r"\*\* Found \d+ unconnected",drc,flags=re.I)[0]
    levels = Counter(re.findall(r";\s*(error|warning)\s*$",main,re.M))
    if sum(levels.values()) == summary["violations"]:
        summary.update(drc_errors=levels["error"],drc_warnings=levels["warning"])
    if erc is not None:
        report = re.search(r"ERC messages:\s*(\d+)\s+Errors\s+(\d+)\s+Warnings\s+(\d+)",erc)
        if not report or int(report[1]) != int(report[2])+int(report[3]):
            raise ValueError("Incomplete ERC report")
        summary.update(erc_errors=int(report[2]),erc_warnings=int(report[3]))
    return summary


def component_counts(media):
    with (media/"bom.csv").open(encoding="utf-8-sig",newline="") as file:
        rows = list(csv.DictReader(file))
    return dict(physical_components=len(rows),matched=sum(r["status"]=="matched" for r in rows),
                unresolved=[r["reference"] for r in rows if r["status"]!="matched"])


def full_outputs(base, schematic):
    media = base/"presentation"
    cad = base/"oomp"
    production = cad/"production"
    exports = json.loads((base/"generated_exports.json").read_bytes())["files"]
    expected = {"oomp/bare.step","oomp/interface.step","oomp/working.kicad.drc"}
    if schematic:
        expected.update({"oomp/working.kicad.erc","presentation/images/schematic.svg"})
    if not expected.issubset(exports):
        raise ValueError(f"Missing KiCad exports: {sorted(expected-set(exports))}")
    for name, digest in exports.items():
        file = checked(base, name)
        if not file.stat().st_size or checksum(file)!=digest:
            raise ValueError(f"Changed or empty KiCad export: {name}")
    for name in ("bare.step","interface.step"):
        with (cad/name).open("rb") as stream:
            if b"ISO-10303-21" not in stream.read(100):
                raise ValueError(f"Invalid STEP header: {name}")
    for name in ("pcb_front","pcb_back","pcb_isometric","pcb_studio"):
        with Image.open(media/"images"/(name+".png")) as image:
            image.load()
            low, high = image.convert("L").getextrema()
            if image.format!="PNG" or min(image.size)<100 or low==high:
                raise ValueError(f"Empty or invalid board image: {name}")
    for name in ("ibom.html","board_explorer.html"):
        body = (media/name).read_bytes().lower()
        if b"<html" not in body or b"<script" not in body or b"</html>" not in body:
            raise ValueError(f"Incomplete interactive file: {name}")
    for name in ("bom_jlc.csv","cpl_jlc.csv"):
        with (production/name).open(encoding="utf-8-sig",newline="") as file:
            if "Designator" not in next(csv.reader(file),[]):
                raise ValueError(f"Missing assembly header: {name}")
    with ZipFile(production/"gerbers_jlc.zip") as archive:
        if not archive.namelist() or archive.testzip() is not None:
            raise ValueError("Empty or damaged Gerber archive")
    drc = (cad/"working.kicad.drc").read_text(encoding="utf-8-sig")
    erc = (cad/"working.kicad.erc").read_text(encoding="utf-8-sig") if schematic else None
    coverage = json.loads((media/"coverage.json").read_bytes())["counts"]
    production_status = read(production/"data/generation_status.yaml")
    return dict(checks=read_checks(drc,erc),assembly=coverage,**component_counts(media),
                production=production_status["status"],
                missing_lcsc=production_status.get("components_missing_lcsc"))


def schematic_status(record, base):
    """Retain the ERC requirement for modern or convertible sources."""
    files = [name.lower() for name in record["source"]["files"]]
    if (base/"oomp/working.kicad_sch").is_file():
        return "present"
    sources = [name for name in files if name.endswith((".sch", ".kicad_sch"))]
    if not sources:
        return "missing"
    if record.get("project_legacy_kicad_sources") and all(
            name.startswith("legacy_kicad/") and name.endswith(".sch") for name in sources):
        return "legacy_unconverted"
    raise ValueError("Original schematic exists but there is no normalized schematic")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    args = parser.parse_args()
    key = args.id
    if not re.fullmatch("oomp_project_github_[a-z0-9_]+",key):
        parser.error("Use the exact board ID")
    data = read(definition_path(ROOT,key))
    if identifier(data)!=key:
        parser.error("Inconsistent board ID")
    base = ROOT/"parts"/key/"oomp_normalized"
    status = schematic_status(data, base)
    print(json.dumps(dict(schematic=status, **full_outputs(base, status=="present")),indent=2))


if __name__=="__main__":
    main()
