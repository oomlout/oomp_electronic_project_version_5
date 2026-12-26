"""Compare preserved Eeschema symbol records with an acquired KiCad PCB. Read only."""
import argparse
from collections import Counter
import json
import re

from boards.definitions.working import read
from kicad_agents import sexpr as sx


def footprints(board):
    result = {}
    unlinked = []
    for fp in sx.board_footprints(board):
        fields = {v[1].lower(): v[2] for tag in ("fp_text", "property")
                  for v in sx.children(fp, tag) if len(v) >= 3}
        ref = fields.get("reference")
        placement = dict(footprint=fp[1], value=fields.get("value"), path=sx.value(fp, "path"),
                         at=sx.child(fp, "at"), pads=[
                             dict(number=p[1], kind=p[2], net=sx.child(p, "net"))
                             for p in sx.children(fp, "pad")])
        if ref is not None and ref.upper() in {"REF**", "REF***", ""} and not placement["path"]:
            unlinked.append(dict(reference=ref, **placement))
            continue
        if not ref or "value" not in fields:
            raise ValueError(f"Ambiguous PCB footprint {ref!r}")
        if ref in result:
            if "placements" not in result[ref]:
                result[ref] = dict(placements=[result[ref]])
            result[ref]["placements"].append(placement)
        else:
            result[ref] = placement
    if not result:
        raise ValueError("No PCB footprint records")
    return result, unlinked


def compare(sheet, pcb):
    """Compare individual units against root paths without inferring a hierarchy."""
    sheet = sheet.replace("\r\n", "\n").lstrip("\ufeff \n")
    if not sheet.startswith("EESchema Schematic File Version"):
        raise ValueError("Expected legacy Eeschema source")
    blocks = re.findall(r"(?ms)^\$Comp\n(.*?)^\$EndComp$", sheet)
    if any(len(re.findall(r"(?m)^\$"+tag+r"$", sheet)) != len(blocks)
           for tag in ("Comp", "EndComp")):
        raise ValueError("Incomplete Eeschema symbol block")
    records = []
    for block in blocks:
        fields = dict(re.findall(r'(?m)^F\s+([012])\s+"((?:\\.|[^"\\])*)"', block))
        ref = fields.get("0")
        if not ref:
            raise ValueError("Missing schematic reference")
        if ref.startswith("#"):
            continue
        unit = re.search(r"(?m)^U\s+\S+\s+\S+\s+([0-9a-fA-F]+)\s*$", block)
        if not unit or "1" not in fields or "2" not in fields:
            raise ValueError(f"Incomplete symbol fields for {ref}")
        expected = dict(value=fields["1"], footprint=fields["2"], path="/"+unit[1])
        if ref not in pcb:
            diff = ["reference"]
        elif "placements" in pcb[ref]:
            diff = ["multiple PCB placements"]
        else:
            diff = [k for k, v in expected.items() if pcb[ref].get(k) != v]
        records.append(dict(reference=ref, symbol=expected, differences=diff))
    counts = Counter(row["reference"] for row in records)
    return dict(symbol_records=len(blocks), non_power_units=len(records),
                matching=sum(not r["differences"] for r in records),
                sheet_references=len(re.findall(r"(?m)^\$Sheet$", sheet)),
                repeated_references=sorted(k for k, v in counts.items() if v > 1),
                repeated_pcb_references=sorted(k for k, v in pcb.items() if "placements" in v),
                pcb_only=sorted(set(pcb)-set(counts)), records=records)


def symbol_inventory(sheet, libraries):
    """Resolve literal legacy symbol names and declared aliases without inferring pins."""
    requested = set(re.findall(r"(?m)^L[ \t]+(\S+)[ \t]+",sheet))
    definitions = {}
    for path, text in libraries.items():
        for block in re.findall(r"(?ms)^DEF[ \t]+(.*?)^ENDDEF[ \t]*\r?$",text):
            if not block.split():
                continue
            name = block.split()[0]
            aliases = [a for line in re.findall(r"(?m)^ALIAS[ \t]+(.+)$",block) for a in line.split()]
            for alias in {name, name.removeprefix("~"), *aliases} & requested:
                definitions.setdefault(alias,[]).append(dict(library=path, definition=name))
    return dict(requested=sorted(requested), found=definitions,
                absent=sorted(requested-set(definitions)),
                multiple=sorted(k for k,v in definitions.items() if len(v)>1))


def inspect(key):
    from boards.ingestion.publish.working import candidates, verified_input
    from boards.cad.working import parse
    commit = dict(candidates()).get(key)
    if not commit:
        raise ValueError("Expected a board ID with a source receipt")
    path, definition = verified_input(key, commit)
    if not definition.get("project_legacy_kicad_sources"):
        raise ValueError("No declared legacy KiCad sources")
    original = path.parent/"original"
    manifest = read(original/"source_manifest.yaml")
    pcb, unlinked = footprints(parse((original/"working.kicad_pcb").read_text(encoding="utf-8-sig")))
    sheets = {}
    libraries = {r["path"]:(original/r["path"]).read_text(encoding="utf-8-sig")
                 for r in manifest["files"] if r["path"].lower().endswith(".lib")}
    for row in manifest["files"]:
        if row.get("role") not in {"root", "supplemental"}:
            continue
        text = (original/row["path"]).read_text(encoding="utf-8-sig")
        report = compare(text, pcb)
        report["symbols"] = symbol_inventory(text,libraries)
        if any(report[k] != row[k] for k in ("symbol_records", "sheet_references")):
            raise ValueError(f"Inventory differs for {row['path']}")
        sheets[row["path"]] = dict(role=row["role"], **report)
    if sum(item["role"] == "root" for item in sheets.values()) != 1:
        raise ValueError("Expected a single declared root sheet")
    return dict(id=key, commit=commit, scope="Record comparison only. Pin maps and nets unchecked.",
                pcb=pcb, unlinked_placeholders=unlinked, sheets=sheets)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    print(json.dumps(inspect(parser.parse_args().id), indent=2))
