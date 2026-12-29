"""Read-only check of the published atlas and every local link target."""
from collections import Counter
import csv
import json
import os
import re

from .files import ATLAS, CONFIG, DEFS, REPORT, ROOT, STATUS, base, digest, load
from .publish import FIELDS
from .survey import AXES, STATES


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify(rows):
    expected = {p.name for p in DEFS.iterdir() if p.is_dir()}
    ids = [r["id"] for r in rows]
    require(len(ids) == len(expected) and set(ids) == expected, "Definition coverage")
    with (REPORT/"boards.csv").open(encoding="utf8", newline="") as stream:
        require([r["id"] for r in csv.DictReader(stream)] == ids, "CSV mismatch")
    page = (REPORT/"index.html").read_text("utf8")
    cards = json.loads(page.split('id="data">', 1)[1].split("</script>", 1)[0])
    require(Counter(c["id"] for c in cards) == Counter(ids), "Search coverage")
    targets = set()

    def link(folder, path):
        if path.startswith("https://oom.lt/"):
            return
        path, _, anchor = path.partition("#")
        target = type(ROOT)(os.path.normpath(folder/path))
        require(target.is_relative_to(ROOT), target)
        targets.add(target)
        if anchor:
            require('id="'+anchor+'"' in pages[target], (target, anchor))

    paths = [REPORT/"README.md", REPORT/"catalogue.md"]
    for field in FIELDS:
        paths.extend((REPORT/field).glob("*.md"))
    pages = {p: p.read_text("utf8") for p in paths}
    for file, body in pages.items():
        for path in re.findall(r"\]\(([^)]+)\)", body):
            link(file.parent, path)
    for path in re.findall(r'href="([^"]+)"', page.split("<script", 1)[0]):
        link(REPORT, path)
    for card in cards:
        require("page" in card["assets"] and "thumbnail" in card["assets"], card["id"])
        for path in card["assets"].values():
            link(base(card["id"]), path)
    for r in rows:
        status = load(base(r["id"])/STATUS)
        require(status == {k: v for k, v in r.items() if k not in ("component", "assets", "gaps")}, r["id"])
        for a in AXES:
            item = status["status"][a]
            require(item["state"] in STATES and item["next_action"], (r["id"], a))
            for path in item["evidence"]:
                link(ROOT, path)
    print("Checking", len(targets), "distinct links and evidence paths")
    missing = sorted(str(p) for p in targets if not p.is_file())
    require(not missing, missing[:10])
    import pymupdf as pdf
    for key in load(CONFIG/"pilot.yaml"):
        folder = base(key)/ATLAS
        ev = json.loads((folder/"evidence.json").read_bytes())
        data = (folder/"guide.pdf").read_bytes()
        require(digest(data) == ev["pdf_sha256"], key)
        require(digest((folder/"thumb.png").read_bytes()) == ev["thumb_sha256"], key)
        with pdf.open(stream=data, filetype="pdf") as doc:
            require(len(doc) == sum(isinstance(v, int) for v in ev["views"].values()), key)
            for p in doc:
                require(p.rect.width == 842 and p.get_drawings() and "CAD reference" in p.get_text(), key)
        for path, sha in ev["sha256"].items():
            require(digest((base(key)/path).read_bytes()) == sha, path)
    print("Verified", len(rows), "status records and five guides")
