"""Refresh only the generated matching tables and square component links."""

import re
from kicad_agents.normalized_readme import board_readme
from kicad_agents.work_queue import load_json, save_json
from boards.presentation.publication.working import digest

BEGIN = "## Component matching\n"
EVIDENCE = "[Per-reference match evidence]"
SQUARE = re.compile(r"<!-- square:start -->.*?<!-- square:end -->", re.S)


def square_links(section, references):
    """Preserve the hierarchy and display text. Update the right column of block tables."""

    def component(item):
        match = re.fullmatch(
            r"\[(.*?)\]\(https://oom\.lt/[\w-]+\)(?: \(candidate\))?|(.+) \(unmatched\)",
            item,
        )
        if not match:
            return item
        label = match[1] or match[2]
        row = references.get(label.partition(" ")[0])
        if not row:
            return item
        if row.get("accepted"):
            return f"[{label}](https://oom.lt/{row['oomp_id']})"
        target = row.get("proposed_oomp_id")
        if target and any(
            c.get("oomp_id") == target for c in row.get("candidates", [])
        ):
            return f"[{label}](https://oom.lt/{target}) (candidate)"
        if row.get("status") == "unmatched":
            return label + " (unmatched)"
        return item

    def block(m):
        return m[1] + " · ".join(component(item) for item in m[2].split(" · ")) + m[3]

    return re.sub(r"(?m)^(\| \[B[^|\n]*<br>[^|\n]* \| )([^|\n]*)( \|)$", block, section)


def refresh_matches(board, *, include_studio=False):
    norm = board / "oomp_normalized"
    path = board / "README.md"
    raw = path.read_bytes()
    old = raw.decode("utf8")
    newline = "\r\n" if "\r\n" in old else "\n"
    text = old.replace("\r\n", "\n")
    matches = load_json(norm / "oomp/matches.json")["references"]
    rendered = board_readme(
        norm / "original", norm, load_json(norm / "presentation/coverage.json")
    )

    def section(body):
        if body.count(BEGIN) != 1 or body.count(EVIDENCE) != 1:
            raise ValueError(f"Cannot identify the generated match tables in {path}")
        start = body.index(BEGIN)
        end = body.index("\n", body.index(EVIDENCE, start))
        return body[start:end]

    if include_studio and "images/pcb_studio.png" not in text:
        studio = next((line for line in rendered.splitlines() if "images/pcb_studio.png" in line), None)
        if studio:
            marker = "<!-- oomp:reference:start -->"
            at = text.index(marker) if marker in text else text.index(BEGIN)
            text = text[:at] + studio + "\n\n" + text[at:]
    before = section(text)
    # Never remove intervening prose, manual headings, or independently generated content.
    for line in before.splitlines():
        if line and not line.startswith(
            (
                "## Component matching",
                "OOMP matched **",
                "### Matched parts",
                "### Unmatched parts",
                "| ",
                EVIDENCE,
                "Every eligible reference has an accepted OOMP match.",
            )
        ):
            raise ValueError(f"Unrecognised content in the matching section of {path}")
    text = text.replace(before, section(rendered), 1)
    text = SQUARE.sub(lambda m: square_links(m[0], matches), text)
    new = text.replace("\n", newline).encode()
    if raw == new:
        return
    if path.read_bytes() != raw:
        raise RuntimeError(f"Board README changed while refreshing {path}")
    path.write_bytes(new)
    ledger = board / "data_not_in_git/published_sha256.json"
    state = load_json(ledger, {})
    state["README.md"] = digest(path)
    save_json(ledger, state)
