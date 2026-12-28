"""Markdown is the primary view. All links work from GitHub and a local clone."""

import os
from html import escape

from ..files import REPORT, ROOT, encode, publish
from .graphics import branch, plate
from .roles import role

PARTS = ROOT / "parts"
NAV = ROOT / "navigation"
START = "<!-- atlas-category:start -->"
END = "<!-- atlas-category:end -->"


def clean(s):
    return (
        escape(str(s or ""), quote=False)
        .replace("|", "&#124;")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("\n", " ")
        .replace("*", "&#42;")
    )


def link(folder, target, title):
    return (
        "["
        + clean(title)
        + "]("
        + os.path.relpath(target, folder).replace("\\", "/")
        + ")"
    )


def ident(path):
    return path.replace("/", "_")


def page(folder, lines, filename="README.md"):
    dst = folder / filename
    section = START + "\n" + "\n".join(lines).strip() + "\n" + END
    old = dst.read_text(encoding="utf8") if dst.is_file() else ""
    if old.count(START) != old.count(END) or old.count(START) > 1:
        raise ValueError(dst)
    if START in old:
        text = old.split(START)[0] + section + old.split(END)[1]
    else:
        text = (old.rstrip() + "\n\n" if old else "") + section + "\n"
    return publish(dst, text)


def trail(folder, path, tree):
    levels = path.split("/")
    paths = ["/".join(levels[:i]) for i in range(1, len(levels) + 1)]
    return " / ".join(
        [link(folder, NAV / "atlas/README.md", "Atlas")]
        + [link(folder, PARTS / ident(p) / "README.md", tree[p]["name"]) for p in paths]
    )


def example(tree, path, d, title, items, address, blocks, pattern):
    folder = PARTS / address
    project = PARTS / d["project_id"]
    item = tree[path]
    is_role = path.startswith("component_role/")
    svg = role(path, item) if is_role else plate(path, item, d, title, items)
    publish(folder / "summary.svg", svg)
    rows = [
        "# " + item["name"] + " · " + clean(title),
        "",
        trail(folder, path, tree),
        "",
        ident(path) + " · " + folder.name + " · " + d["short"],
        "",
        item["definition"],
        "",
        link(folder, project / "README.md", "Board overview")
        + " · "
        + link(folder, PARTS / pattern / "README.md", "Board pattern")
        + " · "
        + link(
            folder,
            project / "oomp_normalized/analysis/functional_blocks.yaml",
            "Source pins and placement",
        )
        + " · "
        + link(folder, folder.parent / "README.md", "Compare examples"),
        "",
    ]
    if is_role:
        rows += [
            "The sketch illustrates the general role. The table records this particular circuit.",
            "",
            f"[![{clean(item['name'])} principle](summary.svg)](summary.svg)",
            "",
        ]
    elif d.get("size_mm") and all(d["size_mm"]):
        w, h = d["size_mm"]
        rows += [
            f"Board bounds {w:g} × {h:g} mm. "
            + (
                "Red marks show the listed references in front view. "
                if any(x["ref"] for x in items)
                else ""
            )
            + (
                "The rectangle shows the measured bounds only."
                if not d.get("outline")
                else "The outline follows the saved PCB geometry."
            ),
            "",
        ]
    rows += [
        "| Reference | Value or footprint | Pin → net | Evidence | Circuit |",
        "|---|---|---|---|---|",
    ]
    for x in items:
        value = x["value"] or x["footprint"] or "Board"
        pinlist = ", ".join(clean(a) + " → " + clean(b) for a, b in x["pins"])
        bid = x["block"]
        source = (
            link(folder, PARTS / blocks[bid] / "README.md", bid)
            if bid in blocks
            else "Project"
        )
        rows.append(
            f"| {clean(x['ref']) or 'Board'} | {clean(value)} | {pinlist or 'See geometry'} | {clean(x['basis'])} | {source} |"
        )
    rows += [
        "",
        item.get(
            "check",
            "Check the original circuit and mechanical drawing before reusing this example.",
        )
        + " These are CAD observations. Verify compatibility and fitted options separately.",
    ]
    if not is_role:
        rows += [
            "",
            f"[![{clean(item['name'])} on {clean(title)}](summary.svg)](summary.svg)",
        ]
    page(folder, rows)
    return svg


def category(tree, path, children, totals, examples, svg):
    key = ident(path)
    item = tree[path]
    name = item["name"]
    part = PARTS / key
    n = totals[path]
    if children:
        svg = branch(path, item, [(tree[p]["name"], totals[p]) for p in children], n)
    if not svg:
        svg = branch(path, item, [("Awaiting CAD evidence", 0)], 0)
    publish(part / "summary.svg", svg)
    metadata = dict(
        id=key,
        path=path.split("/"),
        kind=path.split("/")[0],
        name_readable=name,
        parent_id=ident(path.rsplit("/", 1)[0]) if "/" in path else None,
        **{f"taxonomy_{i}": v for i, v in enumerate(path.split("/"), 1)},
        **item,
        boards=n,
        children=[ident(p) for p in children],
        examples=[
            {"board": s, "path": a, "references": r} for title, s, a, r in examples
        ],
    )
    publish(part / "working.yaml", encode(metadata) + "\n")
    page(
        part,
        [
            "# " + name + " for agents",
            "",
            link(part, part / "README.md", "Overview")
            + " · [Definition and examples](working.yaml) · "
            + link(part, REPORT / "categories.json", "Board index")
            + " · "
            + link(
                part,
                ROOT / "boards/board_atlas/README.md",
                "Rebuild and evidence rules",
            ),
            "",
            "Use the full ID "
            + key
            + ". Paths in the index start at parts. Example numbers are stable within a category. Count distinct boards across descendants. Each association is a discovery aid and may require verification. Inspect the cited pins, reference and original board before reuse.",
        ],
        "README_AI.md",
    )

    def table(folder, entries):
        rows = ["| Example | Board | References |", "|---|---|---|"]
        for title, s, address, refs in entries:
            label = address.split("/")[-1]
            rows.append(
                "| "
                + link(folder, PARTS / address / "README.md", label)
                + " | "
                + link(folder, PARTS / address / "README.md", title + " · " + s)
                + " | "
                + clean(
                    ", ".join(refs[:7]) + (" …" if len(refs) > 7 else "")
                    or "Board format"
                )
                + " |"
            )
        return rows

    for folder in [part, NAV / path]:
        rows = [
            "# " + name,
            "",
            trail(folder, path, tree),
            "",
            item["definition"],
            "",
            f"**{n:,} distinct boards** · "
            + key
            + " · "
            + link(folder, part / "working.yaml", "Data")
            + " · "
            + link(folder, part / "README_AI.md", "AI notes"),
            "",
        ]
        pic = os.path.relpath(part / "summary.svg", folder).replace("\\", "/")
        graphic = f"[![{name}]({pic})]({pic})"
        is_role = path.startswith("component_role/") and not children
        if is_role:
            rows += [graphic, ""]
        if path == "component_role":
            rows += [
                link(
                    folder, REPORT / "component_roles.png", "See all circuit sketches"
                ),
                "",
            ]
        if item.get("check"):
            rows += [
                item["check"]
                + " Exclude "
                + item["exclude"][0].lower()
                + item["exclude"][1:],
                "",
            ]
        if children:
            rows += ["| Group | Boards | What to compare |", "|---|---:|---|"]
            for p in children:
                rows += [
                    "| "
                    + link(folder, PARTS / ident(p) / "README.md", tree[p]["name"])
                    + " | "
                    + str(totals[p])
                    + " | "
                    + tree[p]["definition"]
                    + " |"
                ]
            rows += ["", "One board can appear in several groups.", ""]
        elif examples:
            rows += (
                [
                    "## "
                    + link(
                        folder, part / "example/README.md", f"Browse all {n:,} examples"
                    ),
                    "",
                ]
                + table(folder, examples[:6])
                + [
                    "",
                    "The sketch shows a typical circuit. Check the actual wiring in each example."
                    if path.startswith("component_role/")
                    else "The graphic shows "
                    + link(folder, PARTS / examples[0][2] / "README.md", examples[0][0])
                    + ". Check the recorded evidence before reuse.",
                    "",
                ]
            )
        else:
            rows += [
                "No board met the current evidence rule. This definition is available for future examples.",
                "",
            ]
        if not is_role:
            rows += [graphic]
        if path == "component_role":
            rows += [
                "",
                "## Find a component by its job",
                "",
                "| Role | Purpose |",
                "|---|---|",
            ]
            for p in tree:
                if p.startswith("component_role/") and not any(
                    s.startswith(p + "/") for s in tree
                ):
                    rows += [
                        "| "
                        + link(folder, PARTS / ident(p) / "README.md", tree[p]["name"])
                        + " | "
                        + tree[p]["definition"]
                        + " |"
                    ]
        page(folder, rows)
    if examples:
        folder = part / "example"
        page(
            folder,
            [
                "# " + name + " examples",
                "",
                trail(folder, path, tree),
                "",
                item["definition"],
                "",
                f"Open an example to see why the board appears here. {n:,} boards, one example per board.",
                "",
            ]
            + table(folder, sorted(examples, key=lambda x: (x[0].casefold(), x[1]))),
        )
    return svg
