"""Fill generated landing pages from published matches without replacing authored notes."""
from pathlib import Path
import re

from boards.definitions.working import definition_path,read
from boards.presentation.publication.working import START,END,digest
from kicad_agents.normalized_readme import board_readme, github_viewer_links
from kicad_agents.work_queue import load_json,save_json


def update(board):
    path = board/"README.md"
    norm = board/"oomp_normalized"
    required = ("original/source_manifest.yaml","oomp/matches.json","presentation/part_counts.json",
                "presentation/unmatched_parts.json","generated_reference.json")
    if not path.is_file() or not all((norm/name).is_file() for name in required):
        return False
    ledger = board/"data_not_in_git/published_sha256.json"
    state = load_json(ledger,{})
    current = digest(path)
    if state.get("README.md") != current:
        # The user may be editing this board outside the publication pipeline.
        return False
    text = path.read_text(encoding="utf-8")
    if text.count(START)!=1 or text.count(END)!=1:
        return False
    prefix,_,rest = text.partition(START)
    outside = (prefix + rest.partition(END)[2]).strip()
    record = read(definition_path(board.parents[1],board.name))
    title = record.get("title") or record.get("project_board_name") or record["project_file_basename"]
    generated = (f"# {title}\n\n[Definition](../../config/part_details/{board.name}/working.yaml)"
                 " · [AI notes](README_AI.md)")
    if outside in (generated,generated+"\n\nNo native or converted KiCad PCB available"):
        # A reference-only build may have created the first README before matching.
        new = board_readme(norm/"original",norm,load_json(norm/"presentation/coverage.json"))
    elif "### Matched parts" in text and "### Unmatched parts" in text:
        # Preserve other sections, including hand-written material in older READMEs.
        before, _, tail = text.partition("### Matched parts")
        matches, _, after = tail.partition("### Unmatched parts")
        matches = re.sub(r"(?m)^(\| .*? \| \d+ \| )`([a-z0-9_]+)` \| ",
                         r"\1[`\2`](https://oom.lt/\2) | ", matches)
        def preview(m):
            link = m[2]
            path = "oomp_normalized/presentation/previews/" + Path(link).stem + ".webp"
            if (board/path).is_file():
                return f"[![{m[1]}]({path})]({link})"
            return m[0]
        before = re.sub(r"(?<!\[)!\[([^\]]+)\]\((oomp_normalized/presentation/[^)]+\.png)\)",preview,before)
        new = before + "### Matched parts" + matches + "### Unmatched parts" + after
    else:
        return False
    new = github_viewer_links(new, board.name, norm/'presentation')
    if text == new:
        return False
    if digest(path) != current:
        raise RuntimeError("Board page changed during publication")
    path.write_bytes(new.encode())
    state["README.md"] = digest(path)
    save_json(ledger,state)
    return True
