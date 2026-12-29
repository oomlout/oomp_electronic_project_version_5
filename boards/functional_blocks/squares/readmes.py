"""Generate the GitHub-only navigation and the managed square section of board READMEs."""

import csv
import html
import json
import os
import re
from ..circuits.working import description, published
from ..circuits.diagram import board_svg
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from project_config import PAGES_URL, ROOT

from .working import CAT, OUT, read_board

DOCS = ROOT / "docs/functional_blocks"
WEB = PAGES_URL + "/functional_blocks/squares/"
START = "<!-- square:start -->"
END = "<!-- square:end -->"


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
    from ..examples.working import canonical, lookup

    address = lookup().get("_".join(path))
    if address:
        example = address.split("/")[-1]
        return (
            trail(folder, canonical(path))
            + " / "
            + f"[{example}]({rel(folder, ROOT / 'parts' / address / 'README.md')})"
        )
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


def board_section(d, sample, status, projection=None):
    from boards.board_atlas.categories.working import board_links
    from ..reading.working import purpose

    k = d["short"]
    folder = ROOT / "parts" / d["id"]
    circuit = projection or published()[k]
    modules = circuit["groups"]
    pattern = circuit["pattern"]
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
                ("Board pattern" if len(pattern) > 1 else "Pattern awaiting review")
                + " · "
                + trail(folder, pattern)
                + f" / [{circuit['pattern_example'].split('/')[-1]}]({rel(folder, ROOT / 'parts' / circuit['pattern_example'] / 'README.md')})",
                "",
            ]
        )
    lines.extend(
        [
            f'[<img src="{pic}" width="640" alt="{safe(d["title"]).replace(chr(34), "")} modules">]({pic})',
            "",
        ]
    )
    lines.extend(board_links(d["id"]))
    if sample:
        lines.extend([sample["claim"], ""])
    if status == "partial" and d.get("question"):
        lines.extend(["**Still to verify** · " + safe(d["question"]), ""])
    if any(
        c["basis"] == "inferred" for items in circuit["support"].values() for c in items
    ):
        lines.extend(
            [
                "Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.",
                "",
            ]
        )
    if modules:
        lines.extend(
            [
                " | ".join(
                    f"[{safe(g['name'])}](#circuit-{i})"
                    for i, g in enumerate(modules, 1)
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
    for i, g in enumerate(modules, 1):
        lines.extend(
            [
                f'<a name="circuit-{i}"></a>',
                "### " + safe(g["name"]) + " · " + safe(g["detail"]),
                "",
                *([purpose(g), ""] if purpose(g) else []),
                "| Circuit and taxonomy | Components |",
                "|---|---|",
            ]
        )
        for bid in g["ids"]:
            b = blocks[bid]
            item = circuit["names"][bid]
            name = item["name"] + " · " + item["ref"]
            support = "".join(
                "<br>↳ " + safe(description(c)) for c in circuit["support"].get(bid, [])
            )
            for c in circuit["connectors"].get(bid, []):
                support += "<br>" + safe(c["ref"]) + " · " + trail(folder, c["path"])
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
                + support
                + " | "
                + " · ".join(ref)
                + " |"
            )
        lines.append("")
    return "\n".join(lines), board_svg(d, circuit, pattern, status)


def store(path, text, previous=None):
    if previous is None:
        previous = path.read_bytes().decode("utf8") if path.is_file() else ""
    if previous != text:
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_bytes(text.encode())
        return [path.relative_to(ROOT).as_posix()]
    return []


def update_board(row, samples, circuits=None):
    d = read_board(row)
    folder = ROOT / "parts" / d["id"]
    content, image = board_section(
        d, samples.get(d["short"]), row["status"], (circuits or {}).get(d["short"])
    )
    # Harvest membership is historical. Match links follow the latest local build.
    from boards.build.matches.working import square_links

    matches = folder / "oomp_normalized/oomp/matches.json"
    if matches.is_file():
        content = square_links(content, json.loads(matches.read_bytes())["references"])
    page = folder / "README.md"
    old = page.read_bytes().decode("utf8")
    pic = folder / "oomp_normalized/presentation/module_square.svg"
    if row.get("wave") == "Next":
        # Keep pinned sources and model reports alongside the shared circuit tree.
        from boards.ingestion.expansion.checks import board_readme
        analysis = folder / "oomp_normalized/analysis"
        updated = board_readme(folder, json.loads((analysis / "functional_blocks.yaml").read_bytes()),
                               json.loads((analysis / "classifications.json").read_bytes()), section=content)
    else:
        updated = marked(old, content)
    if "<!-- oomp:blocks:start -->" in updated:
        address = (circuits or published())[d["short"]]["pattern_example"]
        start, _, text = updated.partition("<!-- oomp:blocks:start -->")
        section, end, rest = text.partition("<!-- oomp:blocks:end -->")
        if not end:
            raise ValueError(page)
        section = re.sub(r"\[Board pattern\]\(\.\./board_pattern[\w/]+/README.md\)",
                         f"[Board pattern](../{address}/README.md)", section)
        updated = start + "<!-- oomp:blocks:start -->" + section + end + rest
    return store(page, updated, old) + store(pic, image)


def main():
    with (CAT / "reconciliation/boards.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    data = json.loads(
        (OUT / "index.js").read_text(encoding="utf8").split("=", 1)[1][:-1]
    )
    changes = []
    with ThreadPoolExecutor(max_workers=12) as pool:
        for i, files in enumerate(
            pool.map(
                lambda row: update_board(row, data["samples"], data["circuits"]), rows
            )
        ):
            changes.extend(files)
            if i % 300 == 0:
                print(i, len(changes), flush=True)
    print(len(changes), "board files changed")


if __name__ == "__main__":
    main()
