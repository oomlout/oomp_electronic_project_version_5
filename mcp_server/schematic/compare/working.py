"""Compare assigned terminal sets across design domains without assuming identical net names."""
from collections import Counter, defaultdict

from mcp_server.routing.working import routing
from mcp_server.schematic.query.working import header, networks, net_info
from mcp_server.storage.working import page

METHOD = ("Compare exact reference and pin numbers. A renamed net has the same set of terminals. "
          "Single pins and unassigned pads are reported separately. Differences can result from import, "
          "unit or footprint conventions. This is not ERC, DRC or a routed continuity check.")


def assignments(report, features):
    schematic = {name:{(p["reference"],p["pin"]) for p in pins} for name,pins in networks(report).items()}
    pcb = defaultdict(set)
    reverse = defaultdict(set)
    for name, items in features.items():
        for pad in items:
            if pad["kind"]!="pad" or not pad["number"]:
                continue
            pin = pad["reference"],pad["number"]
            pcb[name].add(pin)
            reverse[pin].add(name)
    return schematic, pcb, reverse


def terminals(pins):
    return [{"reference":r, "pin":n} for r,n in sorted(pins)]


def compare_net(name, expected, pcb, reverse):
    groups = {n for pin in expected for n in reverse.get(pin,()) if n}
    covered = set().union(*(pcb[n] for n in groups))
    missing = {p for p in expected if not reverse.get(p)}
    unassigned = {p for p in expected if reverse.get(p)=={""}}
    extra = covered-expected
    if missing:
        status = "missing_pads"
    elif len(groups)>1:
        status = "multiple_pcb_nets"
    elif len(expected)==1 and not extra:
        status = "single_terminal"
    elif unassigned or not groups:
        status = "unassigned"
    elif extra:
        status = "extra_pads"
    elif name in groups:
        status = "same"
    else:
        status = "renamed"
    return dict(net=name, status=status, terminals=len(expected), pcb_nets=sorted(groups),
                missing_count=len(missing), missing_pads=terminals(missing)[:20],
                unassigned_count=len(unassigned), unassigned_pads=terminals(unassigned)[:20],
                extra_count=len(extra), extra_pads=terminals(extra)[:20])


def comparison(base, report, net, differences_only, offset, limit):
    if net:
        net_info(report,net)
    routing_report, features = routing(base,details=True)
    schematic, pcb, reverse = assignments(report,features)
    rows = [compare_net(name, pins, pcb, reverse) for name,pins in schematic.items()]
    known = set().union(*schematic.values())
    for name,pins in pcb.items():
        if name and pins and not (pins & known):
            rows.append(dict(net=None,status="pcb_only",pcb_nets=[name],extra_count=len(pins),
                             extra_pads=terminals(pins)[:20],terminals=0))
    summary = Counter(r["status"] for r in rows)
    if net:
        rows = [r for r in rows if r["net"]==net]
    if differences_only:
        rows = [r for r in rows if r["status"] not in ("same","renamed","single_terminal")]
    by_name = {n["net"]:n for n in routing_report["nets"]}
    result = page(rows,offset,limit,50)
    for row in result["items"]:
        row["routing"] = [by_name[n] for n in row["pcb_nets"] if n in by_name][:20]
    return dict(**header(report), pcb_sha256=routing_report["pcb_sha256"], board_totals=summary,
                method=METHOD+" Lists of pads and routes are capped at 20 per group.", **result)
