"""Read the published harvest without scanning board folders or starting KiCad."""

import csv
import json
import re
from collections import Counter, defaultdict
from functools import lru_cache

from mcp_server.storage.working import ROOT, page
from ..patterns.classification.working import canonical_block

REPORT = ROOT / "report/functional_blocks"
CAT = REPORT / "harvest/catalogue"
SUMMARY = CAT / "reconciliation/boards.csv"
SQUARES = REPORT / "squares/index.js"
PILOTS = REPORT / "block_search.json"
EXAMPLES = ROOT / "config/functional_blocks/example_numbers.json"
SEARCH = CAT / "search.json"


def version(*files):
    return tuple((p, s.st_mtime_ns, s.st_size) for p in files for s in [p.stat()])


@lru_cache(maxsize=1)
def _catalogue(stamp):
    # The square index contains a JSON assignment, never execute the viewer script.
    raw = SQUARES.read_text(encoding="utf8").strip()
    if not raw.startswith("window.library="):
        raise ValueError("Unexpected square viewer index")
    squares = json.loads(raw.split("=", 1)[1].removesuffix(";"))
    pilot_patterns = {
        r["board"]: r.get("pattern") for r in json.loads(PILOTS.read_bytes())
    }
    records = {}
    with SUMMARY.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            key = row["short"]
            project = row["project_id"]
            title, status, path, pilot = squares["boards"][key]
            if status != row["status"] or key in records:
                raise ValueError(
                    "Square index disagrees with reconciliation. Refresh the harvest outputs."
                )
            circuit = squares.get("circuits", {}).get(key, {})
            recorded = "_".join(
                circuit.get("source_pattern", path)
            ) or pilot_patterns.get(key)
            source = project.removeprefix("oomp_project_github_")
            # Keep multi-word vendor names intact. Mechanical and PCB-only suffixes are functions.
            owner = (
                path[-1]
                if path and source.startswith(path[-1] + "_")
                else source.split("_")[0]
            )
            if source.startswith("soldered_electronics_"):
                owner = "soldered_electronics"
            if source.startswith("sparkfun_x_"):
                owner = "sparkfun_x"
            pattern = "_".join(path) or None
            sample = squares["samples"].get(key)
            proposed = (
                "_".join(p["name"] for p in sample["pattern"]) if sample else None
            )
            records[key] = {
                "board": key,
                "_connectors": squares.get("circuits", {})
                .get(key, {})
                .get("connectors", {}),
                "project": project,
                "title": title,
                "vendor": owner,
                "pattern": pattern,
                "pattern_lineage": ["_".join(path[:n]) for n in range(1, len(path)+1)],
                "source_lineage": ["_".join(circuit["source_pattern"][:n])
                                   for n in range(1, len(circuit.get("source_pattern", []))+1)],
                "pattern_example": circuit.get("pattern_example"),
                "recorded_pattern": recorded,
                "proposed_pattern": proposed if proposed != pattern else None,
                "pattern_facets": circuit.get("pattern_facets", []),
                "classification_pending": len(path) == 1,
                "status": status,
                "pilot": pilot,
                "reason": row["reason"],
                "blocks": int(row["blocks"]),
                "terminals": int(row["terminals"]),
                "analysis_sha256": row["analysis_sha256"],
            }
    return (
        records,
        {b["project"]: k for k, b in records.items()},
        squares["samples"],
        squares["pages"],
    )


def catalogue():
    return _catalogue(version(SUMMARY, SQUARES, PILOTS))


def resolve(identifier):
    records, ids, _, _ = catalogue()
    key = ids.get(identifier, identifier.lower())
    if key not in records:
        raise ValueError(
            "Use an exact project ID or six-character ID from search_board_patterns."
        )
    return records[key]


def brief(board):
    return {
        k: board[k]
        for k in (
            "board",
            "project",
            "title",
            "vendor",
            "pattern",
            "pattern_example",
            "pattern_facets",
            "classification_pending",
            "proposed_pattern",
            "status",
            "pilot",
            "blocks",
        )
    }


def board_summary(project):
    if not all(p.is_file() for p in (SUMMARY, SQUARES, PILOTS)):
        return None
    records, ids, _, _ = catalogue()
    if project in ids:
        return dict(**brief(records[ids[project]]), tool="get_board_blocks")
    return None


@lru_cache(maxsize=1)
def _examples(stamp):
    return json.loads(EXAMPLES.read_bytes())


def examples():
    return _examples(version(EXAMPLES))


def address(part):
    path = examples().get(part)
    if not path:
        raise ValueError(
            "Design missing from example registry. Refresh the published examples."
        )
    family, _, number = path.split("/")
    return {
        "functional_block": family,
        "example": number,
        "example_path": "parts/" + path + "/README.md",
        "legacy_design": part,
    }


def summary():
    if not all(p.is_file() for p in (SUMMARY, SQUARES, PILOTS, EXAMPLES, SEARCH)):
        return {"available": False}
    boards = catalogue()[0]
    return {
        "available": True,
        "boards": len(boards),
        "status": dict(Counter(r["status"] for r in boards.values())),
        "blocks": sum(b["blocks"] for b in boards.values()),
        "patterns": len({b["pattern"] for b in boards.values() if b["pattern"] and not b["classification_pending"]}),
        "awaiting_classification": sum(b["classification_pending"] for b in boards.values()),
        "proposed_rule_examples": len(catalogue()[2]),
        "tools": [
            "search_board_patterns",
            "get_board_blocks",
            "search_functional_blocks",
            "compare_functional_blocks",
        ],
    }


def function_id(value):
    name = "functional_block_" + value.replace("/", "_").removeprefix(
        "functional_block_"
    )
    name = re.sub(r"^functional_block_display_e_?(?:ink|paper)(?=_|$)", "functional_block_display_e_paper", name)
    return re.sub(r"^functional_block_lighting_addressable(?!_led)(?=_|$)", "functional_block_lighting_addressable_led", name)


def ancestry(path):
    """Preserve compound taxonomy levels such as power_supply and addressable_led."""
    if path == "power_supply/bypass":
        # A passive rail bypass alone is not evidence of a supply circuit.
        return (function_id(path),)
    levels = path.split("/")
    return tuple(function_id("/".join(levels[:i])) for i in range(1, len(levels) + 1))


@lru_cache(maxsize=1)
def _index(stamp):
    boards = catalogue()[0]
    aliases = examples()
    grouped = defaultdict(list)
    for path in (PILOTS, SEARCH):
        for row in json.loads(path.read_bytes()):
            key = row["board"]
            family = aliases[row["part"]].split("/")[0]
            if boards[key]["project"] != row["project"] or family != function_id(
                row["path"]
            ):
                raise ValueError(
                    "Mismatched functional block index. Refresh the harvest outputs."
                )
            current = canonical_block(["functional_block", *row["path"].split("/")])
            ancestors = ancestry("/".join(current[1:]))
            # Searchable views point back to the same numbered occurrence.
            # Keep the physical design as the final item for grouping and counts.
            extra = []
            for c in boards[key]["_connectors"].get(row["block"], []):
                path = c["path"]
                for branch in (path[1:], [path[1], *path[3:]]):
                    extra.extend(ancestry("/".join(branch)))
            ancestors = tuple(dict.fromkeys(extra)) + ancestors
            grouped[key].append(
                (
                    row["block"],
                    ancestors,
                    row["part"],
                    row["layout"],
                    tuple(row["components"]),
                    row["role"],
                )
            )
    result = {}
    for key, board in boards.items():
        occurrences = grouped[key]
        if len(occurrences) != board["blocks"] or len(
            {o[0] for o in occurrences}
        ) != len(occurrences):
            raise ValueError("Block counts disagree with reconciliation for " + key)
        functions = {ancestor for _, path, *_ in occurrences for ancestor in path}
        text = " ".join(
            [
                board["title"],
                board["project"],
                key,
                board["pattern"] or "",
                board["recorded_pattern"] or "",
                *board["pattern_facets"],
                board["proposed_pattern"] or "",
                *functions,
                *(s for *_, values, label in occurrences for s in (*values, label)),
            ]
        )
        result[key] = functions, occurrences, text.casefold().replace("_", " ")
    return result


def pattern_prefix(pattern):
    prefix = pattern.lower().replace("/", "_").replace("-", "_").removeprefix("board_pattern_")
    if re.fullmatch(r"(?:display_)?e_?(ink|paper)", prefix):
        prefix = "display_e_paper"
    if prefix in ("lighting_addressable", "lighting_shield_addressable"):
        prefix = "lighting_addressable_led"
    return "board_pattern_" + prefix if prefix and prefix != "board_pattern" else prefix


def pattern_boards(records, prefix):
    """Match complete levels. Historical spellings only apply to retired paths."""
    live = {k for k, row in records.items() if prefix in row["pattern_lineage"]}
    return live or {k for k, row in records.items() if prefix in row["source_lineage"]}


def search(
    query, group_by, pattern, functions, vendor, status, component, offset, limit
):
    records, _, _, _ = catalogue()
    if group_by not in {"pattern", "function", "board"}:
        raise ValueError("group_by must be pattern, function or board")
    if status and status not in {r["status"] for r in records.values()}:
        raise ValueError("Use complete, partial or non-electrical")
    terms = re.sub(r"\be[ _-]?(?:ink|paper)\b", "e paper", query.casefold().replace("_", " ").replace("/", " ")).split()
    required = {function_id(s) for s in functions or []}
    prefix = pattern_prefix(pattern)
    matching = pattern_boards(records, prefix) if prefix else None
    index = _index(version(SUMMARY, SQUARES, PILOTS, EXAMPLES, SEARCH))
    selected = 0
    groups = defaultdict(list)
    for key, (families, occurrences, text) in index.items():
        board = records[key]
        if (
            vendor
            and board["vendor"] != vendor.lower()
            or status
            and board["status"] != status
        ):
            continue
        if matching is not None and key not in matching:
            continue
        if not required <= families or not all(t in text for t in terms):
            continue
        hits = (
            [o for o in occurrences if component in o[4]] if component else occurrences
        )
        if component and not hits:
            continue
        selected += 1
        if group_by == "function":
            for block, path, part, layout, _, _ in hits:
                groups[path[-1]].append((key, block, part, layout))
        elif group_by == "pattern":
            groups[board["pattern"]].append(
                (key, None, None, None)
            )
        else:
            relevant = [
                o[0]
                for o in occurrences
                if required.intersection(o[1]) or component and o in hits
            ]
            groups[key] = dict(
                **brief(board),
                recorded_pattern=board["recorded_pattern"],
                reason=board["reason"][:350],
                matching_blocks=relevant,
            )
    if group_by == "board":
        items = sorted(
            groups.values(),
            key=lambda r: (r["status"] != "complete", r["blocks"], r["board"]),
        )
    else:
        items = []
        for name, group in groups.items():
            keys = {item[0] for item in group}
            sample = min(
                group,
                key=lambda o: (
                    records[o[0]]["status"] != "complete",
                    records[o[0]]["blocks"],
                    o[0],
                ),
            )
            row = {
                "boards": len(keys),
                "vendors": dict(Counter(records[k]["vendor"] for k in sorted(keys))),
                "statuses": dict(Counter(records[k]["status"] for k in sorted(keys))),
                "example_board": sample[0],
            }
            if group_by == "function":
                row.update(
                    functional_block=name,
                    occurrences=len(group),
                    examples=len({g[2] for g in group}),
                    example_block=sample[1],
                )
            else:
                row.update(
                    pattern=name,
                    proposed_bindings=sum(
                        bool(records[k]["proposed_pattern"]) for k in keys
                    ),
                )
            items.append(row)
        items.sort(
            key=lambda r: (
                -r["boards"],
                r.get("functional_block") or r.get("pattern") or "",
            )
        )
    return dict(
        **page(items, offset, limit, 50),
        group_by=group_by,
        matching_boards=selected,
        scope="Recorded assignments with proposed viewer patterns labelled separately. Co-occurrence does not establish a connection or qualify a design.",
    )
