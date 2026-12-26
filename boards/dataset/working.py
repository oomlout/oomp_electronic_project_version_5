"""Read-only source adapter for the saved OOMP Project MCP exports."""
import gzip
import json
import re
from collections import defaultdict

import yaml
from mcp_server.schematic.compare.working import assignments, compare_net
from mcp_server.schematic.export.working import inputs, fingerprint
from mcp_server.storage.working import ROOT, design, digest
from kicad_agents import sexpr as sx


def read(path):
    return json.loads(path.read_bytes())


def inventory(root=ROOT):
    rows, excluded = [], []
    for path in sorted((root/"parts").glob("*/oomp_normalized/mcp_assets/routing_manifest.json")):
        board = path.parents[2].name
        sch = path.parent/"schematic/manifest.json"
        if not sch.exists():
            excluded.append([board, "no schematic"])
            continue
        source = root/"config/part_details"/board/"original/source_manifest.yaml"
        m = yaml.safe_load(source.read_bytes()) if source.exists() else {}
        repo = str(m.get("upstream_repository") or "")
        repo = repo.removesuffix(".git").rstrip("/")
        rows.append(dict(board_id=board, repository=repo, revision=m.get("upstream_ref"),
                         design=m.get("upstream_design"), pcb_sha256=read(path)["pcb_sha256"],
                         schematic_sha256=read(sch)["source_sha256"]))
    return partition(rows, excluded)


def partition(rows, excluded):
    # Connect revisions, copies and shared upstream repositories transitively before sampling.
    parent = {}
    def find(k):
        parent.setdefault(k,k)
        while k != parent[k]:
            parent[k] = parent[parent[k]]
            k = parent[k]
        return k
    for row in rows:
        fallback = re.sub(r'_(current|version_.*)$', '', row["board_id"])
        for key in [row["schematic_sha256"], (row["repository"] or fallback).casefold()]:
            a,b = find(row["pcb_sha256"]), find(key)
            parent[max(a,b)] = min(a,b)
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        pair = (row["pcb_sha256"], row["schematic_sha256"])
        if pair in seen:
            excluded.append([row["board_id"], "duplicate source pair"])
            continue
        seen.add(pair)
        family = digest(find(pair[0]).encode())[:20]
        row["family"] = family
        groups[family].append(row)
    weights = {"train":.8, "validation":.1, "test":.1}
    counts = dict.fromkeys(weights, 0)
    output = []
    for key in sorted(groups, key=lambda k:(-len(groups[k]),k)):
        split = max(weights, key=lambda s:weights[s]*len(seen)-counts[s])
        counts[split] += len(groups[key])
        for row in groups[key]:
            output.append(dict(row,split=split))
    return sorted(output,key=lambda r:digest(r["board_id"].encode())), excluded


def verified(folder, manifest, name):
    data = (folder/name).read_bytes()
    if digest(data) != manifest["files"][name]:
        raise ValueError(f"Damaged MCP asset {folder/name}")
    return data


class Board:
    def __init__(self, row, root=ROOT):
        self.meta = row
        base = root/"parts"/row["board_id"]/"oomp_normalized"
        cache = base/"mcp_assets"
        sch = cache/"schematic"
        sm, rm = read(sch/"manifest.json"), read(cache/"routing_manifest.json")
        source, self.files = inputs(base)
        self.report = json.loads(verified(sch,sm,"netlist.json"))
        self.pdf = verified(sch,sm,"sheets.pdf")
        self.routing = json.loads(verified(cache,rm,"routing.json"))
        self.features = json.loads(gzip.decompress(verified(cache,rm,"features.json.gz")))
        if not (row["board_id"] == self.report["board_id"] == self.routing["board_id"]
                and row["schematic_sha256"] == self.report["source_sha256"] == sm["source_sha256"]
                == fingerprint(source,self.files)
                and row["pcb_sha256"] == self.routing["pcb_sha256"] == rm["pcb_sha256"]
                == digest(design(base).read_bytes())):
            raise ValueError(f"Stale source or identity mismatch for {row['board_id']}")
        self.meta.update(scope=self.report.get("scope","project"), warnings=self.report["warnings"],
                         schematic_source=source, pcb_source=rm["source"])
        self.symbols = {s["reference"]:s for s in self.report["symbols"]}
        self.nets, self.pcb, reverse = assignments(self.report,self.features)
        self.matches = {n:compare_net(n,p,self.pcb,reverse) for n,p in self.nets.items()}
        self.pads = defaultdict(list)
        for group in self.features.values():
            for x in group:
                if x["kind"]=="pad" and x["number"]:
                    self.pads[x["reference"]].append(x)

    def sheets(self):
        for sheet in self.report["sheets"]:
            if sheet["source"] not in self.files:
                continue
            items = sx.loads(self.files[sheet["source"]].decode("utf-8-sig"))
            wires, symbols = [], {}
            for item in items[1:]:
                if sx.tag(item)=="wire":
                    pts = sx.child(item,"pts")
                    points = [tuple(map(float,xy[1:3])) for xy in sx.children(pts,"xy")]
                    if len(points)==2 and points[0]!=points[1]:
                        wires.append(tuple(points))
                elif sx.tag(item)=="symbol":
                    props = {p[1]:p[2] for p in sx.children(item,"property") if len(p)>2}
                    ref = props.get("Reference")
                    uid = sx.value(item,"uuid")
                    if ref in self.symbols and uid and self.symbols[ref]["value"]==props.get("Value"):
                        symbols[ref] = uid
            yield sheet, wires, symbols
