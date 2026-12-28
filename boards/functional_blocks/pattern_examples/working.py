"""Publish a technical pattern once and each source board once under it."""

from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv, json, re
from ..examples.working import (
    PARTS,
    NAV,
    CAT,
    MAKERS,
    clean,
    encode,
    link,
    title,
    write,
    require,
    ROOT,
)
from ..patterns.identity import addresses
from ..circuits.working import published
from project_config import PAGES_URL


def source_owner(project):
    key = project.removeprefix("oomp_project_github_")
    return next(
        (m for m in sorted(MAKERS, key=len, reverse=True) if key.startswith(m + "_")),
        key.split("_")[0],
    )


def tree():
    circuits = published()
    addresses(circuits, verify=True)
    with (CAT / "reconciliation/boards.csv").open(encoding="utf-8-sig") as f:
        boards = {r["short"]: r for r in csv.DictReader(f)}
    require(circuits.keys() == boards.keys(), "Board pattern index incomplete")
    lib = json.loads(
        (ROOT / "report/functional_blocks/squares/index.js")
        .read_bytes()
        .split(b"=", 1)[1]
        .rstrip(b";\n\r")
    )
    children = defaultdict(set)
    direct = defaultdict(list)
    members = defaultdict(list)
    for k, c in circuits.items():
        path = tuple(c["pattern"])
        folder = c["pattern_example"]
        require(folder.startswith("_".join(path) + "/example/"), folder)
        project = boards[k]["project_id"]
        row = dict(
            board=k,
            project=project,
            vendor=source_owner(project),
            title=lib["boards"][k][0],
            status=boards[k]["status"],
            address=folder,
            source_pattern="_".join(c.get("source_pattern", path)),
        )
        if c.get("assignment_basis"):
            row["assignment_basis"] = c["assignment_basis"]
        for i in range(1, len(path) + 1):
            if i > 1:
                children[path[: i - 1]].add(path[:i])
            members[path[:i]].append(row)
        direct[path].append(row)
    for rows in direct.values():
        rows.sort(key=lambda r: r["address"])
    return members, children, direct


def managed(file, body, verify):
    start, end = "<!-- pattern-examples:start -->", "<!-- pattern-examples:end -->"
    old = file.read_text(encoding="utf8") if file.is_file() else ""
    chunk = start + "\n" + body.strip() + "\n" + end
    if start in old:
        require(old.count(start) == old.count(end) == 1, file)
        new = old.split(start)[0] + chunk + old.split(end)[1]
    else:
        for marker in ("board-pattern", "square", "catalogue-blocks"):
            old = re.sub(
                "<!-- " + marker + ":start -->.*?<!-- " + marker + ":end -->",
                "",
                old,
                flags=re.S,
            )
        new = (old.rstrip() + "\n\n" if old.strip() else "") + chunk + "\n"
    return write(file, new, verify)


def publish(specs, verify=False):
    from ..reading.working import frequency, board_contents
    from ..summary_preview.working import pattern_svg

    members, children, direct = tree()
    circuits = published()
    lib = json.loads(
        (ROOT / "report/functional_blocks/squares/index.js")
        .read_bytes()
        .split(b"=", 1)[1]
        .rstrip(b";\r\n")
    )
    lookup = defaultdict(dict)
    for name, hits in lib["designs"].items():
        for k, b in hits:
            lookup[k][b] = lib["examples"][name]

    def family(path):
        key = "_".join(path)
        folder = PARTS / key
        nav = NAV.joinpath(*path)
        rows = members[path]
        local = direct.get(path, [])
        sample = min(
            local or rows,
            key=lambda r: (
                r["board"] != "d42e21",
                r["status"] != "complete",
                r["board"],
            ),
        )
        label = specs.get(key, {}).get("name_readable", title(path[-1]))
        sub = sorted(children.get(path, ()))
        summary = dict(
            id=key,
            kind="board_pattern",
            path=path,
            children=["_".join(p) for p in sub],
            ideal=None,
            example_count=len(local),
            board_count=len(rows),
            **{f"taxonomy_{i}": v for i, v in enumerate(path, 1)},
        )
        n = write(
            folder / ("catalogue.yaml" if key in specs else "working.yaml"),
            encode(summary),
            verify,
        )
        if key in specs:
            n += write(folder / "working.yaml", encode(specs[key]), verify)
        # A branch includes the same descendants as its Markdown board count.
        diagram = pattern_svg(key, label, [circuits[r["board"]] for r in rows])
        n += write(folder / "pattern.svg", diagram, verify)
        for base in (folder, nav):
            md = [
                "# " + label,
                "",
                " / ".join(
                    f"[{v}]({link(base, NAV.joinpath(*path[: i + 1], 'README.md'))})"
                    for i, v in enumerate(path)
                ),
                "",
            ]
            if key in specs:
                spec = specs[key]
                md.extend([spec["description"], ""])
                for field in ("required", "optional"):
                    if spec[field]:
                        md.extend(
                            [
                                "**"
                                + field.capitalize()
                                + "** · "
                                + " · ".join(
                                    f"[{v.removeprefix('functional_block_').replace('_', ' ')}]({link(base, PARTS / v / 'README.md')})"
                                    for v in spec[field]
                                ),
                                "",
                            ]
                        )
            md += [
                "<!-- square:start -->",
                f"[{len(rows):,} boards in this branch]({link(base, folder / 'README.md')}) · [Navigation]({link(base, nav / 'README.md')}) · [AI notes]({link(base, folder / 'README_AI.md')})",
                "",
            ]
            pic = link(
                base,
                PARTS
                / sample["project"]
                / "oomp_normalized/presentation/module_square.svg",
            )
            md.extend(
                [
                    f'[<img src="{link(base, folder / "pattern.svg")}" width="390" alt="{clean(label)} observed module frequencies">]({link(base, folder / "pattern.svg")}) '
                    f'[<img src="{pic}" width="390" alt="{sample["board"]} board example">]({link(base, PARTS / sample["address"] / "README.md")})',
                    "",
                    "<!-- square:end -->",
                    "",
                ]
            )
            if local:
                md.extend(frequency(base, local, circuits))
                md.extend(
                    [
                        f"## [Examples · {len(local):,}]({link(base, folder / 'example/README.md')})",
                        "",
                    ]
                )
                for r in local[:6]:
                    md.append(
                        f"- [{r['address'].split('/')[-1]}]({link(base, PARTS / r['address'] / 'README.md')}) · {clean(r['title'])} · {r['board']}"
                    )
                md.append("")
            if sub:
                md += ["## More specific patterns", ""]
                md.extend(
                    f"- [{title(p[-1])}]({link(base, NAV.joinpath(*p, 'README.md'))}) · {len(members[p])}"
                    for p in sub
                )
            body = "\n".join(md)
            n += managed(base / "README.md", body, verify)
            if key in specs:
                n += managed(base / "CATALOGUE.md", body, verify)
        ai = f"# {key}\n\n[Technical pattern](README.md) · [Record](working.yaml)\n\nCount source boards once. Use the example address for a specific board. Vendor and the original pattern ID are provenance. A branch count includes descendants. An example is evidence of one implementation. No ideal has been selected."
        n += managed(folder / "README_AI.md", ai, verify)
        if key in specs:
            n += managed(folder / "CATALOGUE_AI.md", ai, verify)
        if local:
            lines = [
                "# " + label + " examples",
                "",
                "[Pattern](../README.md)",
                "",
                "| Example | Board | Source | Review |",
                "|---|---|---|---|",
            ]
            for r in local:
                ex = r["address"].split("/")[-1]
                lines.append(
                    f"| [{ex}]({ex}/README.md) | {clean(r['title'])} · {r['board']} | {r['vendor']} | {r['status']} |"
                )
                out = PARTS / r["address"]
                board = PARTS / r["project"]
                url = link(out, board / "README.md")
                image = link(
                    out, board / "oomp_normalized/presentation/module_square.svg"
                )
                data = dict(kind="board_pattern_example", parent=key, example=ex, **r)
                n += write(out / "working.yaml", encode(data), verify)
                body = [
                    f"# {clean(r['title'])} · {ex}",
                    "",
                    f"[{key}](../../README.md) · [Compare examples](../README.md) · [Project]({url}#inside-the-board) · [Interactive square]({PAGES_URL}/functional_blocks/squares/?board={r['board']})",
                    "",
                    f'[<img src="{image}" width="540" alt="{r["board"]} modules">]({url}#inside-the-board)',
                    "",
                    f"Source · {r['vendor']} · {r['board']} · {r['status']}",
                    "",
                    f"[Record](working.yaml) · [Analysis]({link(out, board / 'oomp_normalized/analysis/functional_blocks.yaml')})",
                ]
                if r.get("assignment_basis"):
                    body += ["", r["assignment_basis"]]
                body += board_contents(out, circuits[r["board"]], lookup[r["board"]])
                n += managed(out / "README.md", "\n".join(body), verify)
            n += managed(folder / "example/README.md", "\n".join(lines), verify)
        return n

    with ThreadPoolExecutor(10) as pool:
        count = sum(pool.map(family, sorted(members)))
    print(
        len(members),
        "technical board patterns,",
        sum(len(v) for v in direct.values()),
        "examples,",
        count,
        "files changed",
        flush=True,
    )


if __name__ == "__main__":
    from ..patterns.working import records
    import sys

    publish(records(), "--check" in sys.argv)
