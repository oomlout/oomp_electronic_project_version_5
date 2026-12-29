"""Read bounded evidence from the exact analysis used at reconciliation."""

import json
from collections import Counter
from ...patterns.classification.working import canonical_block

import yaml

from boards.functional_blocks.mcp.working import (
    address,
    ancestry,
    brief,
    catalogue,
    resolve,
)
from mcp_server.storage.working import ROOT, board_dir, checked, design, digest, page


def pattern_roles(pattern, blocks):
    """Check recorded family coverage separately from prototype qualification rules."""
    path = checked(ROOT, "config", "functional_blocks", "board_patterns.yaml")
    if not pattern or not path.is_file():
        return None
    specs = yaml.load(
        path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    )
    if pattern.startswith("board_pattern_sensor_"):
        file = checked(ROOT, "config", "functional_blocks", "sensor_measurements.yaml")
        measurements = yaml.load(file.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
        specs.extend(dict(info, path=["board_pattern", *name.split("/")])
                     for name, info in measurements.items())
    lineage = []
    for spec in specs:
        key = "_".join(spec["path"])
        if len(spec["path"]) > 1 and (pattern == key or pattern.startswith(key + "_")):
            lineage.append(spec)
    lineage.sort(key=lambda spec: len(spec["path"]))
    if not lineage:
        return None
    paths = {b["id"]: ancestry(b["category_path"]) for b in blocks}
    result = {
        "definition": "_".join(lineage[-1]["path"]),
        "description": lineage[-1]["description"],
        "scope": "Family presence only. Empty lists mean no recorded block for this role. Check the actual external interface.",
    }
    for role in ("required", "optional"):
        result[role] = {
            family: [key for key, levels in paths.items() if family in levels]
            for spec in lineage
            for family in spec.get(role, [])
        }
    return result


def inspect(identifier):
    board = resolve(identifier)
    base = board_dir(board["project"])
    path = checked(base, "analysis", "functional_blocks.yaml")
    raw = path.read_bytes()
    if digest(raw) != board["analysis_sha256"]:
        raise ValueError(
            "Analysis changed since reconciliation. Refresh the harvest before using it."
        )
    data = (
        json.loads(raw)
        if raw.lstrip().startswith(b"{")
        else yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
    )
    if (data["project_id"], data["short"], len(data["blocks"])) != (
        board["project"],
        board["board"],
        board["blocks"],
    ):
        raise ValueError("Block analysis identity or count mismatch")
    ev = data["evidence"]
    expected = ev.get("pcb_sha256")
    pcb = design(base)
    current = digest(pcb.read_bytes())
    samples, pages = catalogue()[2:]
    sample = samples.get(board["board"])
    qualification = None
    if sample:
        if sample["id"] != board["project"] or set(sample["blocks"]) != {
            b["id"] for b in data["blocks"]
        }:
            raise ValueError("Proposed rule bindings do not match this board")
        qualification = {
            "state": "proposed",
            "claim": sample["claim"],
            "checks": sample["matches"],
            "modules": [
                {k: m[k] for k in ("name", "role", "ids")} for m in sample["modules"]
            ],
        }
    warnings = list(ev.get("warnings") or [])
    if not expected or current != expected:
        warnings.append(
            "PCB hash missing or changed. This is a historical partition. Do not combine with current routing."
        )
    files = {
        ext: checked(base, "presentation", "functional_blocks." + ext)
        .relative_to(ROOT)
        .as_posix()
        for ext in ("pdf", "png", "html")
        if checked(base, "presentation", "functional_blocks." + ext).is_file()
    }
    context = dict(
        **board,
        pattern_evidence=qualification,
        pattern_roles=pattern_roles(board["pattern"], data["blocks"]),
        review_required=data.get("review_required"),
        observations=data.get("observations"),
        issues=data.get("issues", []),
        warnings=warnings,
        membership_method=data.get("membership_method"),
        initial_review=data.get("review_status"),
        analysis=path.relative_to(ROOT).as_posix(),
        pcb_sha256=expected,
        pcb_current=current == expected,
        schematic_sha256=ev.get("schematic_sha256"),
        coordinates=data.get("coordinates"),
        files=files,
        viewer=pages + "/functional_blocks/squares/?board=" + board["board"],
    )
    data["_connectors"] = context.pop("_connectors", {})
    return context, data


def select(data, block):
    result = next((b for b in data["blocks"] if b["id"] == block), None)
    if not result:
        raise ValueError("Unknown block. List the board with get_board_blocks first.")
    return result


def references(b):
    return list(dict.fromkeys([b["primary"], *b["supporting"]]))


def overview(b):
    return dict(
        block=b["id"],
        label=b["label"],
        description=b.get("description"),
        category=b["category"],
        function_path="/".join(canonical_block(["functional_block", *b["category_path"].split("/")])[1:]),
        primary=b["primary"],
        references=references(b),
        layout=b["layout"],
        review=b.get("review"),
        confidence=b.get("confidence"),
        children_count=len(b.get("children") or b.get("nested") or []),
        net_count=len(b["terminals"]),
        **address(b["part_id"]),
    )


def component(data, b, ref):
    item = data["components"][ref]
    family = item.get("oomp_id")
    candidate = item.get("candidate_id")
    status = "matched" if family else "candidate" if candidate else "unknown"
    if item.get("physical_bom") is False and not family and not candidate:
        status = "outside_physical_bom"
    fields = {
        k: item.get(k)
        for k in (
            "value",
            "footprint",
            "symbol",
            "side",
            "pad_centroid_mm",
            "physical_bom",
            "placements",
            "schematic_reference",
        )
    }
    return dict(
        reference=ref,
        role="primary" if ref == b["primary"] else "supporting",
        units=b.get("units", {}).get(ref),
        harvest_match=status,
        oomp_id=family,
        candidate_id=candidate,
        part_url="https://oom.lt/" + family if family else None,
        **fields,
    )


def terminals(data, b):
    # Net membership omits unassigned pins. For those use the leaf, or the
    # pilot's explicit units when one physical package spans several blocks.
    for ref in references(b):
        item = data["components"][ref]
        units = b.get("units", {}).get(ref)
        for pin in item["pins"]:
            number = str(pin["pin"])
            member = ref + "." + number
            net = pin.get("net")
            leaf = (pin.get("leaf") or "").split("/")[0]
            if leaf and leaf != b["id"]:
                continue
            if not leaf and units and pin.get("unit") not in units:
                continue
            member_of_net = member in b["terminals"].get(net, [])
            yield {
                "net": net,
                "terminal": member,
                "reference": ref,
                "pin": number,
                "pin_evidence": pin,
                "listed_on_block_net": member_of_net,
                "pads": [
                    p for p in item.get("pads", []) if str(p.get("number")) == number
                ],
            }


def net_records(data, b):
    routing = data.get("routing") or {}
    routes = routing.get("routes", {})
    aliases = routing.get("aliases", {})
    for net, members in b["terminals"].items():
        route = routes.get(aliases.get(net, net)) or {}
        yield {
            "net": net,
            "terminals": members,
            "peer_blocks": b.get("ports", {}).get(net, []),
            "pcb_net": route.get("pcb") or aliases.get(net),
            "whole_net": {
                k: route[k]
                for k in ("length_mm", "segments", "vias", "layer_mm", "zones")
                if k in route
            }
            or None,
        }


def get(identifier, block, reference, net, view, offset, limit):
    ctx, data = inspect(identifier)
    result = {
        "board": ctx,
        "scope": "Saved harvest. Check get_components for current matches. Shared nets do not prove continuity.",
    }
    if not block:
        if view:
            raise ValueError("Specify a block for a detail view")
        rows = [
            overview(b)
            for b in data["blocks"]
            if (not reference or reference in references(b))
            and (
                not net
                or any(
                    t["net"] == net and (not reference or t["reference"] == reference)
                    for t in terminals(data, b)
                )
            )
        ]
        return dict(**result, view="blocks", **page(rows, offset, limit, 50))
    b = select(data, block)
    result["block"] = dict(
        **overview(b),
        signatures=b["signatures"],
        reuse_basis=b.get("reuse_basis"),
        viewer=ctx["viewer"] + "&block=" + block,
    )
    if block in data["_connectors"]:
        result["block"]["connectors"] = data["_connectors"][block]
    view = view or ("terminals" if net or reference else "components")
    if view == "terminals":
        rows = [
            t
            for t in terminals(data, b)
            if (not reference or t["reference"] == reference)
            and (not net or net == t["net"])
        ]
    elif reference or net:
        raise ValueError(
            "Use view=terminals when filtering a block by reference or net"
        )
    elif view == "components":
        rows = [component(data, b, r) for r in references(b)]
    elif view == "children":
        from boards.functional_blocks.circuits.working import support

        result["bypass"] = support(data).get(block, [])
        rows = b.get("children") or b.get("nested") or []
    elif view == "nets":
        rows = list(net_records(data, b))
        result["routing_scope"] = (data.get("routing") or {}).get(
            "scope"
        ) or "No saved routing summary"
    else:
        raise ValueError("Choose components, children, nets or terminals")
    return dict(**result, view=view, **page(rows, offset, limit, 50))


def comparison_side(identifier, block):
    ctx, data = inspect(identifier)
    b = select(data, block)
    rows = [component(data, b, r) for r in references(b)]
    return dict(
        **brief(ctx),
        **overview(b),
        signatures=b["signatures"],
        review_required=ctx["review_required"],
        issues=ctx["issues"],
        reason=ctx["reason"],
        warnings=ctx["warnings"],
        primary_value=rows[0]["value"],
        components=[
            {
                k: r[k]
                for k in (
                    "reference",
                    "value",
                    "footprint",
                    "oomp_id",
                    "candidate_id",
                    "pad_centroid_mm",
                    "side",
                )
            }
            for r in rows
        ],
        interface_nets=sorted(b.get("ports", {})),
        size_mm=data.get("size_mm"),
        analysis=ctx["analysis"],
        analysis_sha256=ctx["analysis_sha256"],
        pcb_sha256=ctx["pcb_sha256"],
        pcb_current=ctx["pcb_current"],
        viewer=ctx["viewer"] + "&block=" + block,
    )


def compare(board_a, block_a, board_b, block_b):
    a, b = comparison_side(board_a, block_a), comparison_side(board_b, block_b)
    checks = {}
    for field in (
        "topology",
        "selection",
        "circuit",
        "boundary",
        "placement",
        "routing",
        "schematic",
    ):
        left, right = a["signatures"].get(field), b["signatures"].get(field)
        checks[field] = (
            "unavailable"
            if not left or not right
            else "same"
            if left == right
            else "different"
        )

    def counts(side):
        return Counter((r["value"], r["footprint"]) for r in side["components"])

    def difference(left, right):
        return [
            {"value": v, "footprint": p, "count": count}
            for (v, p), count in (counts(left) - counts(right)).items()
        ]

    return {
        "a": a,
        "b": b,
        "same_function": a["functional_block"] == b["functional_block"],
        "same_example": a["legacy_design"] == b["legacy_design"],
        "signature_comparison": checks,
        "extra_in_a": difference(a, b),
        "extra_in_b": difference(b, a),
        "scope": "Value and footprint counts use literal source labels. Signatures compare saved evidence only. "
        "Layout numbers are local to one example. Verify pinout and constraints before reuse.",
    }
