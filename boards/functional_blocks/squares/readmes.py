"""Generate the GitHub-only navigation and the managed square section of board READMEs."""

import csv
import html
import json
import os
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from project_config import PAGES_URL, ROOT

from .working import CAT, OUT, read_board

DOCS = ROOT / "docs/functional_blocks"
WEB = PAGES_URL + "/functional_blocks/squares/"
START = "<!-- square:start -->"
END = "<!-- square:end -->"
PALETTE = {
    "indicator": "ff508d",
    "lighting": "ff508d",
    "power_supply": "ffda24",
    "connector": "244bea",
    "communication": "244bea",
    "programming": "b197ff",
    "controller": "16dfb3",
    "test": "ff874b",
    "sensor": "64dcff",
    "analog": "ffad7e",
    "configuration": "d0ed5c",
    "unresolved": "d9dbe5",
}


def rel(folder, target):
    return os.path.relpath(target, folder).replace("\\", "/")


def safe(s):
    return (
        html.escape(str(s or ""), quote=False)
        .replace("|", "&#124;")
        .replace("[", "&#91;")
        .replace("]", "&#93;")
        .replace("\n", " ")
    )


def nice(s):
    return s.replace("_", " ").capitalize()


def trail(folder, path):
    from ..examples.working import lookup
    address = lookup().get("_".join(path))
    if address:
        parent, _, example = address.split("/")
        stop = next(i for i in range(1,len(path)) if "_".join(path[:i])==parent)
        return trail(folder,path[:stop])+" / "+f"[{example}]({rel(folder, ROOT/'parts'/address/'README.md')})"
    return " / ".join(
        f"[{v}]({rel(folder, ROOT / 'navigation' / Path(*path[: i + 1]) / 'README.md')})"
        for i, v in enumerate(path)
    )


def marked(old, body, after_title=False):
    assert old.count(START) == old.count(END) <= 1
    segment = START + "\n" + body.strip() + "\n" + END
    if START in old:
        return old.split(START)[0] + segment + old.split(END)[1]
    if "<!-- catalogue-blocks:start -->" in old and not after_title:
        return old.replace(
            "<!-- catalogue-blocks:start -->",
            segment + "\n\n<!-- catalogue-blocks:start -->",
            1,
        )
    if after_title:
        title = re.search(r"^# .+$", old, re.MULTILINE)
        at = (
            title.end()
            if title and "<!-- catalogue-blocks:start -->" not in old[: title.end()]
            else 0
        )
        return old[:at] + "\n\n" + segment + "\n\n" + old[at:]
    return old.rstrip() + "\n\n" + segment + "\n"


def groups(d, sample):
    if sample:
        return sample["modules"]
    m = defaultdict(list)
    for b in d["blocks"]:
        m[b["path"][1]].append(b)
    return [
        dict(
            name=nice(role),
            role=role,
            ids=[b["id"] for b in bs],
            detail=str(len({p["ref"] for b in bs for p in b["items"]})) + " parts"
            if len(bs) > 1
            else bs[0]["title"],
        )
        for role, bs in m.items()
    ]


def svg(d, modules, pattern, status):
    title = d["title"]
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 840" width="840" height="840" font-family="Arial,sans-serif">',
        "<title>" + html.escape(title) + "</title>",
        '<rect width="840" height="840" rx="6" fill="#101125"/>',
    ]

    def text(x, y, label, fs, width, fg="white", mono=False):
        s = html.escape(str(label or ""))
        z = min(fs, width / (max(1, len(str(label))) * (0.61 if mono else 0.62)))
        font = "monospace" if mono else "Arial,sans-serif"
        out.append(
            f'<text x="{x}" y="{y}" font-family="{font}" font-size="{z:.1f}" font-weight="{400 if mono else 700}" fill="{fg}">{s}</text>'
        )

    text(22, 48, title, 36, 790)
    text(
        22,
        81,
        "_".join(pattern) or "Board pattern unassigned",
        21,
        790,
        "#31edc4",
        True,
    )
    if not modules:
        text(
            24,
            440,
            "Non-electrical board"
            if status == "non-electrical"
            else "No verified circuit partition",
            33,
            780,
        )
    n = len(modules)
    cols = 1 if n == 1 else 2 if n < 9 else 3 if n <= 15 else 4
    rows = (n + cols - 1) // cols
    for i, g in enumerate(modules):
        row = i // cols
        count = min(cols, n - row * cols)
        w = 824 / count
        h = 736 / rows
        x, y = 12 + (i % cols) * w, 100 + row * h
        if n == 3:
            w = 824 if i == 0 else 412
            x = 424 if i == 2 else 12
            y = 100 if i == 0 else 468
        color = PALETTE.get(g["role"], "16dfb3")
        fg = "white" if color == "244bea" else "#101125"
        out.append(
            f'<rect x="{x}" y="{y}" width="{w - 8}" height="{h - 8}" rx="5" fill="#{color}"/>'
        )
        text(
            x + 15,
            y + 32,
            str(len(g["ids"])) + (" block" if len(g["ids"]) == 1 else " blocks"),
            18,
            w - 38,
            fg,
        )
        text(x + 15, y + h - 77, g["name"], 38 if h > 180 else 24, w - 37, fg)
        text(x + 15, y + h - 48, g["detail"], 21, w - 37, fg)
        text(x + 15, y + h - 23, "functional_block_" + g["role"], 17, w - 37, fg, True)
    return "".join(out) + "</svg>\n"


def board_section(d, sample, status):
    k = d["short"]
    folder = ROOT / "parts" / d["id"]
    modules = groups(d, sample)
    pattern = [p["name"] for p in sample["pattern"]] if sample else d["pattern"]
    blocks = {b["id"]: b for b in d["blocks"]}
    pic = "oomp_normalized/presentation/module_square.svg"
    url = PAGES_URL + "/parts/" + d["id"] + "/functional_blocks.html"
    lines = [
        "## Inside the board",
        "",
        f"[Browse by function]({rel(folder, DOCS / 'README.md')}) · [Interactive square]({WEB}?board={k}) · [PCB and schematic]({url})",
        "",
    ]
    if pattern:
        lines.extend(
            [
                ("Proposed pattern" if sample else "Recorded pattern")
                + " · "
                + trail(folder, pattern),
                "",
            ]
        )
    lines.extend(
        [
            f'[<img src="{pic}" width="440" alt="{safe(d["title"]).replace(chr(34), "")} modules">]({pic})',
            "",
        ]
    )
    if sample:
        lines.extend([sample["claim"], ""])
    if modules:
        lines.extend(
            [
                " | ".join(
                    f"[{g['name']}](#{g['role'].replace('_', '-')}-blocks)"
                    for g in modules
                ),
                "",
            ]
        )
    else:
        lines.extend(
            [
                "Non-electrical board."
                if status == "non-electrical"
                else "Circuit membership remains unverified.",
                "",
            ]
        )
    for g in modules:
        lines.extend(
            [
                "### " + g["role"].replace("_", " ").capitalize() + " blocks",
                "",
                "| Circuit and taxonomy | Components |",
                "|---|---|",
            ]
        )
        for bid in g["ids"]:
            b = blocks[bid]
            name = sample["blocks"][bid]["name"] if sample else b["title"]
            ref = []
            for p in b["items"]:
                label = safe(p["ref"]) + " " + safe(p["value"])
                if p["match"]:
                    ref.append("[" + label + "](https://oom.lt/" + p["match"] + ")")
                elif p["candidate"]:
                    ref.append(
                        "["
                        + label
                        + "](https://oom.lt/"
                        + p["candidate"]
                        + ") (candidate)"
                    )
                else:
                    ref.append(label + " (unmatched)")
            lines.append(
                f"| [{bid} · {safe(name)}]({WEB}?board={k}&block={bid})<br>"
                + trail(folder, b["path"])
                + " | "
                + " · ".join(ref)
                + " |"
            )
        lines.append("")
    return "\n".join(lines), svg(d, modules, pattern, status)


def store(path, text, previous=None):
    if previous is None:
        previous = path.read_bytes().decode("utf8") if path.is_file() else ""
    if previous != text:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(text.encode())
        return [path.relative_to(ROOT).as_posix()]
    return []


def update_board(row, samples):
    d = read_board(row)
    folder = ROOT / "parts" / d["id"]
    content, image = board_section(d, samples.get(d["short"]), row["status"])
    # Harvest membership is historical. Match links follow the latest local build.
    from boards.build.matches.working import square_links
    matches = folder / "oomp_normalized/oomp/matches.json"
    if matches.is_file():
        content = square_links(content, json.loads(matches.read_bytes())["references"])
    page = folder / "README.md"
    old = page.read_bytes().decode("utf8")
    pic = folder / "oomp_normalized/presentation/module_square.svg"
    return store(page, marked(old, content), old) + store(pic, image)


def main():
    with (CAT / "reconciliation/boards.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    data = json.loads(
        (OUT / "index.js").read_text(encoding="utf8").split("=", 1)[1][:-1]
    )
    changes = []
    with ThreadPoolExecutor(max_workers=12) as pool:
        for i, files in enumerate(
            pool.map(lambda row: update_board(row, data["samples"]), rows)
        ):
            changes.extend(files)
            if i % 300 == 0:
                print(i, len(changes), flush=True)
    print(len(changes), "board files changed")


if __name__ == "__main__":
    main()
