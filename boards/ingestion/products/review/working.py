"""Attach an explicitly reviewed first-party SKU to a completed ingestion."""
from argparse import ArgumentParser
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from boards.definitions.working import read, update_inputs
from boards.ingestion.products.working import evidence, harvest
from boards.ingestion.publish.working import can_resume, candidates, completed, verified_input
from boards.ingestion.status.working import ROOT, STATE
from kicad_agents.work_queue import queue_lock


def reviewed_candidate(record, saved, number, title):
    """Resolve a single missing-family finding locally after checking vendor and CAD evidence."""
    owner = record["project_github_user"].casefold()
    repo = f"{owner}/{record['project_github_repository']}".casefold()
    finding = saved.get("pcb_match", {})
    reason = "Board family is missing from the source"
    candidates = finding.get("candidates", [])
    previous = saved.get("previous_project", {})
    version = previous.get("version", {})
    suffix = {"eagle": ".brd", "kicad": ".kicad_pcb"}.get(record.get("project_source_format","kicad"))
    if (finding.get("status") != "review" or finding.get("reason") != reason
            or len(candidates) != 1 or not suffix or saved.get("project")
            or saved.get("title") != title or str(saved.get("product_id")) != number
            or saved.get("provider") != owner):
        raise ValueError("Expected one missing-family review candidate with this title and SKU")
    candidate = candidates[0]
    if (candidate.get("reason") != reason or candidate.get("repository","").casefold() != repo
            or candidate.get("git_ref") != record["project_git_ref"]
            or candidate.get("path") != record["project_file_path"] + suffix
            or f"{previous.get('github_user')}/{previous.get('github_repository')}".casefold() != repo
            or version.get("project_file_path") != record["project_file_path"]
            or version.get("git_ref") != record["project_git_ref"]
            or version.get("source_format","kicad") != record.get("project_source_format","kicad")):
        raise ValueError("Harvest candidate and previous design must both match this board")
    # A reviewed product link is not an endorsement of the harvested board category.
    return {k:saved[k] for k in ("provider","product_id","title","product_url")}


def decision(record, text, number, title, reason, *, confirm_candidate=False):
    if (not re.fullmatch(r"[0-9]+", number) or not title.strip() or not reason.strip()
            or any("\n" in s or "\r" in s for s in (title, reason))):
        raise ValueError("Provide the numeric product ID, vendor title and evidence")
    owner = record["project_github_user"].casefold()
    accepted, _, ids = evidence(record, text, 0)
    if number not in ids:
        raise ValueError("Product not linked in the original vendor README")
    if record.get("project_products"):
        raise ValueError("Preserve existing product assignments")
    saved = harvest().get((owner, number), [])
    if confirm_candidate:
        if len(saved) != 1 or ids != [number]:
            raise ValueError("Expected a single harvest record and a single vendor product")
        item = reviewed_candidate(record, saved[0], number, title)
    elif saved:
        matches = [p for p in accepted if str(p["product_id"]) == number]
        if len(matches) != 1 or matches[0]["title"] != title:
            raise ValueError("Check harvest identity, title and board path")
        item = matches[0]
    else:
        route = "product" if owner == "adafruit" else "products"
        item = dict(provider=owner, product_id=number, title=title,
                    product_url=f"https://www.{owner}.com/{route}/{number}")
    notes = list(record.get("project_review_notes", []))
    notes.append(f"Reviewed {owner} product {number}. {reason}")
    return dict(project_products=[item], project_review_notes=notes)


def install(paths, changes, validate):
    """Prepare all YAML edits before publishing. Roll back only our own changes."""
    originals = {p:p.read_bytes() for p in paths}
    with TemporaryDirectory(dir=paths[0].parent) as temp:
        staged = {}
        for index, path in enumerate(paths):
            copy = Path(temp)/str(index)/path.name
            copy.parent.mkdir()
            copy.write_bytes(originals[path])
            update_inputs(copy, changes)
            if read(copy) != dict(read(path), **changes):
                raise ValueError("Unexpected metadata change")
            staged[path] = (copy, copy.read_bytes())
        written = []
        try:
            for path, (copy, _) in staged.items():
                if path.read_bytes() != originals[path]:
                    raise ValueError("Concurrent metadata edit")
                copy.replace(path)
                written.append(path)
            if not validate():
                raise ValueError("Recheck failed after product review")
        except BaseException:
            for path in reversed(written):
                copy, expected = staged[path]
                if path.read_bytes() == expected:
                    copy.write_bytes(originals[path])
                    copy.replace(path)
            raise


def review(key, commit, number, title, reason, apply=False, confirm_candidate=False):
    if (not re.fullmatch(r"oomp_project_github_[a-z0-9_]+", key)
            or dict(candidates()).get(key) != commit or completed().get(key) != commit):
        raise ValueError("Expected an acquired, completed board at this commit")
    board = ROOT/"parts"/key
    with queue_lock(board/"data_not_in_git"):
        path, record = verified_input(key,commit)
        if "README.upstream.md" not in record["source"]["files"] or not can_resume(key,commit):
            raise ValueError("Missing vendor README or stale publication")
        text = (path.parent/"original/README.upstream.md").read_text(encoding="utf8",errors="replace")
        changes = decision(record, text, number, title, reason, confirm_candidate=confirm_candidate)
        paths = (path, ROOT/"parts_source"/key/"working.yaml", board/"working.yaml")
        for target in paths:
            data = read(target)
            if any(data.get(k) != record.get(k) for k in changes):
                raise ValueError("Published metadata disagrees with the definition")
        if apply:
            install(paths, changes, lambda: can_resume(key,commit))
            receipt = dict(time=datetime.now(timezone.utc).isoformat(), id=key, commit=commit,
                           product=changes, reason=reason, verified=True, confirm_candidate=confirm_candidate)
            with (STATE/"product_reviews.jsonl").open("a",encoding="utf8") as log:
                print(json.dumps(receipt), file=log)
        return changes


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    for arg in ("key","commit","number","title","reason"):
        cli.add_argument(arg)
    cli.add_argument("--apply", action="store_true", help="Write and verify the reviewed change")
    cli.add_argument("--confirm-candidate", action="store_true",
                     help="Confirm a single missing-family candidate after checking the vendor and CAD")
    print(json.dumps(review(**vars(cli.parse_args())), indent=2))
