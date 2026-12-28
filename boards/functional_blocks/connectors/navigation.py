"""Group numbered examples by connector use and physical interconnect."""

from collections import defaultdict
from .working import title
from ..examples.working import NAV, PARTS, link, clean

ROOT = ("functional_block", "connector")


def routes(c):
    path = tuple(c["path"])
    yield path
    # Physical index is a cross-reference, not a second design.
    yield ROOT + path[3:]


def index(data):
    from ..circuits.working import published

    groups = defaultdict(list)
    children = defaultdict(set)
    boards = published()
    for name, hits in data[0].items():
        for h in hits:
            k, b = h["board"], h["block"]
            for c in boards.get(k, {}).get("connectors", {}).get(b, []):
                record = (h, c, data[-1][name])
                groups[ROOT].append(record)
                for route in routes(c):
                    for n in range(3, len(route) + 1):
                        groups[route[:n]].append(record)
                        children[route[: n - 1]].add(route[:n])
    return groups, children


def section(tree, path, existing, pages):
    groups, children = tree
    rows = groups[path]
    folder = NAV.joinpath(*path)
    lines = []
    if not existing:
        lines += [
            "# " + title(path[-1]),
            "",
            " / ".join(
                f"[{v}]({link(folder, NAV.joinpath(*path[: i + 1], 'README.md'))})"
                for i, v in enumerate(path)
            ),
            "",
        ]
    lines += [
        "## Connector groups" if existing else "## Matching connectors",
        "",
        f"{len(rows):,} connector references on {len({h['board'] for h, c, a in rows}):,} boards. [Classification guide]({link(folder, NAV.parent / 'boards/functional_blocks/connectors/README.md')})",
        "",
    ]
    if path == ROOT:
        lines += [
            "Choose a use or browse by physical format. Both routes lead to the same numbered examples.",
            "",
        ]
    if children.get(path):
        lines += ["| Group | Boards | Connectors |", "|---|---:|---:|"]
        for dest in sorted(children[path]):
            hits = groups[dest]
            lines.append(
                f"| [{title(dest[-1])}]({dest[-1]}/README.md) | {len({r[0]['board'] for r in hits}):,} | {len(hits):,} |"
            )
        lines.append("")
    if path == ROOT:
        return lines
    direct = [row for row in rows if path in routes(row[1])]
    if not direct:
        return lines
    table = [
        "| Contacts | Pitch | Use | Board and reference | Footprint | Design |",
        "|---|---|---|---|---|---|",
    ]
    lines += ["### Examples at this level", ""]
    entries = []
    for h, c, address in sorted(
        direct,
        key=lambda row: (
            row[1]["contacts"],
            row[1]["role"],
            row[0]["title"],
            row[1]["ref"],
        ),
    ):
        count = c["contacts"]
        n = {"dual_row": 2, "triple_row": 3}.get(c["rows"])
        dims = f"{n} × {count // n}" if n else (str(count) if count else "Unknown")
        pitch = f"{c['pitch_mm']:g} mm" if c["pitch_mm"] else "Unknown"
        board = link(folder, PARTS / h["project"] / "README.md")
        target = link(folder, PARTS / address / "README.md")
        role = link(folder, NAV.joinpath(*c["path"], "README.md"))
        entries.append(
            (
                count,
                f"| {dims} | {pitch} | [{title(c['role'])}]({role}) | [{clean(h['title'])} · {h['board']} · {h['block']} · {clean(c['ref'])}]({board}#inside-the-board) | {clean(c['footprint'])} | [{address.split('/')[-1]}]({target}) |",
            )
        )
    if len(entries) <= 150 or pages is None:
        lines += table + [row for _, row in entries]
    else:
        for start in range(0, len(entries), 150):
            batch = entries[start : start + 150]
            first, last = batch[0][0], batch[-1][0]
            size = f"{first} contacts" if first == last else f"{first}–{last} contacts"
            page = start // 150 + 1
            file = f"connectors_{page:03d}.md"
            lines.append(f"- [Page {page} · {size}]({file}) · {len(batch)} references")
            pages[file] = [
                "# " + " / ".join(title(v) for v in path[2:]),
                "",
                "[All sizes](README.md)",
                "",
                *table,
                *(row for _, row in batch),
            ]
    return lines + [""]
