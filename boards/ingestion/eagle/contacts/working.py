"""Compare selected Eagle contacts across a pinned PCB and schematic. Read only."""
import argparse
import csv
from collections import defaultdict
import json
from math import isfinite
import re
from xml.etree import ElementTree as ET

from boards.ingestion.eagle.feather.working import named, one, positions


class Contacts:
    def __init__(self, board, sheet):
        self.board, self.sheet = board, sheet
        self.pads, self.symbols = {}, {}
        self.members = defaultdict(set)
        for signal in board.findall(".//board/signals/signal"):
            net = signal.attrib["name"]
            for contact in signal.findall("contactref"):
                key = contact.attrib["element"], contact.attrib["pad"]
                if self.pads.setdefault(key, net) != net:
                    raise ValueError(f"Conflicting PCB nets at {key}")
                self.members[net].add(key)
        for signal in sheet.findall(".//schematic/sheets/sheet/nets/net"):
            net = signal.attrib["name"]
            for pin in signal.findall("segment/pinref"):
                key = tuple(pin.attrib[k] for k in ("part", "gate", "pin"))
                if self.symbols.setdefault(key, net) != net:
                    raise ValueError(f"Conflicting schematic nets at {key}")

    def rows(self, ref):
        element = named(self.board, ".//board/elements/element", ref)
        part = named(self.sheet, ".//schematic/parts/part", ref)
        library = named(self.sheet, ".//schematic/libraries/library", part.attrib["library"])
        group = named(library, "devicesets/deviceset", part.attrib["deviceset"])
        device = named(group, "devices/device", part.attrib["device"])
        package = element.attrib["package"]
        if device.get("package") != package or element.get("library") != part.get("library"):
            raise ValueError(f"Library or package mismatch at {ref}")
        mapping = {}
        for link in device.findall("connects/connect"):
            for pad in link.attrib["pad"].split():
                if pad in mapping:
                    raise ValueError(f"Ambiguous mapping for {ref}.{pad}")
                mapping[pad] = link.attrib["gate"], link.attrib["pin"]
        lands = list(positions(self.board, element))
        actual = {pad for pad, xy in lands}
        required = set(mapping) | {pad for name, pad in self.pads if name == ref}
        used = {(gate, pin) for name, gate, pin in self.symbols if name == ref}
        if (not lands or len(lands) != len(actual) or not required <= actual
                or not used <= set(mapping.values())):
            raise ValueError(f"Check missing or duplicated contacts at {ref}")
        rows = []
        for pad, xy in lands:
            gate, pin = mapping.get(pad, (None, None))
            pcb = self.pads.get((ref, pad))
            sch = self.symbols.get((ref, gate, pin))
            if pcb != sch:
                raise ValueError(f"{ref}.{pad} has PCB net {pcb} and schematic net {sch}")
            peers = sorted(self.members.get(pcb, set()) - {(ref, pad)})
            rows.append(dict(pad=pad, gate=gate, pin=pin, net=pcb, xy=xy,
                             mapped=pad in mapping, contacts=peers))
        return rows

    def chain(self, first, input_pin, output_pin, end_ref, end_pad):
        """Walk point-to-point links only. The final pad must be an explicit endpoint."""
        order = []
        seen = set()
        ref, expected = first, None
        while True:
            if ref in seen:
                raise ValueError(f"Loop at {ref}")
            seen.add(ref)
            rows = self.rows(ref)
            def signal(name):
                return one([r for r in rows if r["pin"] == name], f"{ref} {name} pin")
            start, finish = signal(input_pin), signal(output_pin)
            if not start["net"] or (expected and start["pad"] != expected):
                raise ValueError(f"Check data input at {ref}")
            order.append(dict(reference=ref, input_net=start["net"], output_net=finish["net"]))
            ref, expected = one(finish["contacts"], f"destination on {ref} {output_pin}")
            if (ref, expected) == (end_ref, end_pad):
                endpoint = one([r for r in self.rows(ref) if r["pad"] == expected], "endpoint")
                if not endpoint["mapped"] or endpoint["net"] != finish["net"]:
                    raise ValueError("Unverified endpoint")
                return order


def verify_guide(board, references, rows, all_pads=False):
    """Compare one-to-one contact tables in the two coordinate systems."""
    published = defaultdict(list)
    for entry in rows:
        if entry["reference"] in references:
            published[entry["reference"], entry["pin"]].append(entry)
    offsets = []
    smd = 0
    unmapped = []
    for ref, source in references.items():
        element = named(board, ".//board/elements/element", ref)
        library = named(board, ".//board/libraries/library", element.get("library"))
        package = named(library, "packages/package", element.get("package"))
        layers = {p.get("name"): p.get("layer") for p in package.findall("smd")}
        mirrored = "M" in element.get("rot", "")
        for contact in source:
            pad = contact["pad"]
            if not contact["mapped"]:
                unmapped.append([ref, pad])
                if not all_pads:
                    continue
            row = one(published.pop((ref, pad), []), f"published {ref}.{pad}")
            net = contact["net"] or ""
            alias = re.sub(r"!([-A-Za-z0-9_]+)(?:!|$)", r"~{\1}", net)
            if row["net"] not in {net, alias}:
                raise ValueError(f"Check net at {ref}.{pad}")
            if pad in layers:
                if layers[pad] not in {"1", "16"}:
                    raise ValueError(f"Check original copper layer at {ref}.{pad}")
                expected = "back" if (layers[pad] == "16") != mirrored else "front"
                if row["side"] != expected:
                    raise ValueError(f"Check surface at {ref}.{pad}")
                smd += 1
            x, y = contact["xy"]
            offsets.append((float(row["x"]) - x, float(row["y"]) + y))
    if published or not offsets:
        raise ValueError(f"Review extra or missing contacts for {list(references)}")
    if not all(isfinite(v) for pair in offsets for v in pair):
        raise ValueError("Non-finite contact coordinates")
    spread = [max(axis) - min(axis) for axis in zip(*offsets)]
    if max(spread) >= .01:
        raise ValueError(f"Check relative positions, offset spread in mm {spread}")
    return dict(contacts=len(offsets), surface_lands=smd, unmapped=unmapped,
                offset_spread_mm=[round(d, 6) for d in spread])


def inspect(key, references, chain=None, check_guide=False, all_pads=False):
    from boards.ingestion.publish.working import candidates, verified_input
    commit = dict(candidates()).get(key)
    if not commit or not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", key):
        raise ValueError("Expected a board with a source receipt")
    path, record = verified_input(key, commit)
    original = path.parent / "original"
    if record["source"]["format"] != "eagle" or not (original / "working.sch").is_file():
        raise ValueError("Expected a paired Eagle design")
    check = Contacts(ET.parse(original / "working.brd"), ET.parse(original / "working.sch"))
    result = dict(id=key, commit=commit, references={r: check.rows(r) for r in references})
    if chain:
        result["chain"] = check.chain(*chain)
    if check_guide or all_pads:
        from project_config import ROOT
        table = ROOT/"parts"/key/"oomp_normalized/presentation/pinout.csv"
        with table.open(encoding="utf-8-sig", newline="") as stream:
            result["guide"] = verify_guide(check.board, result["references"], csv.DictReader(stream), all_pads)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id")
    parser.add_argument("references", nargs="+")
    parser.add_argument("--chain", nargs=5, metavar=("FIRST","INPUT","OUTPUT","END","PAD"))
    parser.add_argument("--check-guide", action="store_true",
                        help="Check the published pins, nets, relative positions and SMD faces")
    parser.add_argument("--all-pads", action="store_true",
                        help="Require every physical pad in the guide including unmapped lands")
    args = parser.parse_args()
    print(json.dumps(inspect(args.id, args.references, args.chain, args.check_guide, args.all_pads), indent=2))
