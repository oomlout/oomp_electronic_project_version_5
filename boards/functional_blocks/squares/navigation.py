"""Build the GitHub function index and link representative branches to their examples."""

import csv
import json
from collections import defaultdict
from pathlib import Path

from project_config import PAGES_URL, ROOT
from .working import CAT, FEATURED, OUT
from .readmes import (
    DOCS,
    WEB,
    marked,
    nice,
    rel,
    safe,
    store,
    trail,
)


def main():
    with (CAT / "reconciliation/boards.csv").open(encoding="utf8") as f:
        projects = {
            r["short"]: ROOT / "parts" / r["project_id"] for r in csv.DictReader(f)
        }
    lib = json.loads(
        (OUT / "index.js").read_text(encoding="utf8").split("=", 1)[1][:-1]
    )
    boards = lib["boards"]
    by = defaultdict(lambda: defaultdict(list))
    paths = {}
    for raw, hits in lib["designs"].items():
        path = raw.split("/")
        by[path[1]][path[2]].extend(hits)
        for i in range(1, len(path) + 1):
            if i <= 2 or any(k in FEATURED for k, b in hits):
                prefix = tuple(path[:i])
                paths.setdefault(prefix, []).extend(hits)
    for k in FEATURED:
        for path in (boards[k][2], [v["name"] for v in lib["samples"][k]["pattern"]]):
            for i in range(1, len(path) + 1):
                paths.setdefault(tuple(path[:i]), []).append(
                    (k, lib["samples"][k]["target"])
                )
    changed = []

    def boardlink(folder, k):
        return f"[{safe(boards[k][0])} · {k}]({rel(folder, projects[k] / 'README.md')}#inside-the-board)"

    def view(k, b):
        return f"[{b}]({WEB}?board={k}&block={b})"

    def pic(folder, k, width=310):
        return f'<img width="{width}" src="{rel(folder, projects[k] / "oomp_normalized/presentation/module_square.svg")}" alt="{k} modules">'

    landing = [
        "# Browse by function",
        "",
        "Choose a board below or follow a function to the boards that use it. The board pages list the circuit taxonomy, references and matched components. The block number opens the interactive view.",
        "",
        "[Board patterns](../../navigation/board_pattern/CATALOGUE.md) · [Header functions](../../navigation/functional_block/connector/header/BY_FUNCTION.md) · [Project index](../../navigation/oomp/project/github/README.md)",
        "",
        "| MCU breakout | Single pixel | Pixel chain |",
        "|---|---|---|",
        "| "
        + " | ".join(
            "["
            + pic(DOCS, k)
            + "]("
            + rel(DOCS, projects[k] / "README.md")
            + "#inside-the-board)"
            for k in FEATURED
        )
        + " |",
        "| " + " | ".join(boardlink(DOCS, k) for k in FEATURED) + " |",
        "",
        "## Functions",
        "",
        "| Function | Boards | Block instances | Examples |",
        "|---|---:|---:|---|",
    ]
    for role, cats in sorted(by.items()):
        folder = DOCS / role
        hits = [h for items in cats.values() for h in items]
        landing.append(
            f"| [{nice(role)}]({role}/README.md) | {len(set(k for k, b in hits))} | {len(hits)} | "
            + ", ".join(nice(c) for c in sorted(cats, key=lambda c: -len(cats[c]))[:4])
            + " |"
        )
        lines = [
            "# " + nice(role),
            "",
            "[All functions](../README.md) · "
            + trail(folder, ["functional_block", role]),
            "",
            "Choose a board name for its component table or a block number for the interactive square.",
            "",
            " · ".join(f"[{nice(c)}](#{c.replace('_', '-')})" for c in sorted(cats)),
            "",
        ]
        for c, entries in sorted(cats.items()):
            lines += [
                "## " + nice(c),
                "",
                trail(folder, ["functional_block", role, c]),
                "",
                "| Board | Blocks |",
                "|---|---|",
            ]
            groups = defaultdict(list)
            for k, b in entries:
                groups[k].append(b)
            entries_md = []
            for k, ids in sorted(groups.items(), key=lambda v: boards[v[0]][0].lower()):
                entries_md.append(
                    "| "
                    + boardlink(folder, k)
                    + " | "
                    + " · ".join(
                        view(k, b) for b in sorted(ids, key=lambda b: int(b[1:]))
                    )
                    + " |"
                )
            if len(hits) > 1200:
                lines = lines[:-2]
                batches = [[]]
                for record in entries_md:
                    if sum(map(len, batches[-1])) + len(record) > 180000:
                        batches.append([])
                    batches[-1].append(record)
                for num, records in enumerate(batches, 1):
                    file = folder / f"{c}-{num}.md"
                    title = nice(c) + (
                        f" · {num} of {len(batches)}" if len(batches) > 1 else ""
                    )
                    changed += store(
                        file,
                        "\n".join(
                            [
                                "# " + title,
                                "",
                                f"[Back to {nice(role)}](README.md#{c.replace('_', '-')})",
                                "",
                                "| Board | Blocks |",
                                "|---|---|",
                                *records,
                                "",
                            ]
                        ),
                    )
                    lines.append(f"- [{title}]({file.name}) · {len(records)} boards")
            else:
                lines += entries_md
            lines.append("")
        changed += store(folder / "README.md", "\n".join(lines))
    changed += store(DOCS / "README.md", "\n".join(landing) + "\n")
    for path, hits in paths.items():
        if path[0] == "functional_block":
            # Numbered examples and their navigation have a separate owner.
            continue
        k, b = min(
            hits,
            key=lambda v: FEATURED.index(v[0]) if v[0] in FEATURED else len(FEATURED),
        )
        for folder in (
            ROOT / "parts" / "_".join(path),
            ROOT / "navigation" / Path(*path),
        ):
            page = folder / "README.md"
            if not page.exists():
                continue
            old = page.read_bytes().decode("utf8")
            browse = (
                DOCS / path[1]
                if len(path) > 1 and path[0] == "functional_block"
                else DOCS
            )
            intro = [
                f"[Browse by function]({rel(folder, browse / 'README.md')}) · "
                + trail(folder, path),
                "",
                f"[{pic(folder, k, 360)}]({rel(folder, projects[k] / 'README.md')}#inside-the-board)",
                "",
                boardlink(folder, k)
                + " · [Open "
                + b
                + " in the square]("
                + WEB
                + "?board="
                + k
                + "&block="
                + b
                + ")",
            ]
            if path[0] == "board_pattern":
                intro[-1] = boardlink(folder, k) + f" · [Open square]({WEB}?board={k})"
            if len(hits) > 1 and len(hits) < 15:
                intro += [
                    "",
                    " · ".join(
                        boardlink(folder, j)
                        for j in dict.fromkeys(j for j, i in hits)
                        if j != k
                    ),
                ]
            if "<!-- catalogue-blocks:start -->" in old and old.split("<!-- square:end -->")[-1].lstrip().startswith(
                "<!-- catalogue-blocks:start -->"
            ):
                intro.insert(0, "## Browse this branch\n")
            new = marked(old, "\n".join(intro), after_title=True)
            if "<!-- catalogue-blocks:start -->" in new:
                import re

                new = re.sub(
                    r"\]\((?:\.\./)*(parts/oomp_project_[^/]+)/oomp_normalized/presentation/functional_blocks\.html",
                    lambda m: "](" + PAGES_URL + "/" + m[1] + "/functional_blocks.html",
                    new,
                )
            changed += store(page, new, old)
    print(len(changed), "index and example pages changed")


if __name__ == "__main__":
    main()
