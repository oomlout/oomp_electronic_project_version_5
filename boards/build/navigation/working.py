"""Reconcile the live navigation publishers and quarantine only their obsolete pages."""

import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

from boards.board_atlas.categories.working import definitions
from boards.board_atlas.files import ROOT, digest, publish
from boards.board_atlas.publish import FIELDS

NAV = ROOT / "navigation"
ARCHIVE = ROOT / "data_not_in_git/navigation_archive"
HEADER = "functional_block/connector/header/"
LINK = re.compile(r'\]\(([^)\n]+)\)|(?:src|href)="([^"\n]+)"')


def required(project_pages):
    from boards.functional_blocks.connectors.navigation import index, routes
    from boards.functional_blocks.examples.working import dataset
    from boards.functional_blocks.pattern_examples.working import tree

    pages = {p.relative_to(NAV).as_posix() for p in project_pages}
    if not {"README.md", "oomp/project/github/README.md"} <= pages:
        raise ValueError("Refusing incomplete project navigation")
    data = dataset()
    groups, _ = index(data)
    for path in set(data[2].values()) | set(groups):
        name = "/".join(path)
        pages.add(name + "/README.md")
        if (NAV / name / "CATALOGUE.md").is_file():
            pages.add(name + "/CATALOGUE.md")
        if path in groups and len(path) > 2:
            direct = sum(path in routes(c) for _, c, _ in groups[path])
            if direct > 150:
                pages.update(
                    f"{name}/connectors_{i + 1:03d}.md"
                    for i in range((direct + 149) // 150)
                )
    pages.add(HEADER + "BY_FUNCTION.md")
    header = (NAV / HEADER / "BY_FUNCTION.md").read_text(encoding="utf8")
    types = set(re.findall(r"\]\((by_function/[a-z0-9_]+\.md)\)", header))
    if not types:
        raise ValueError("Empty header index")
    pages.update(HEADER + filename for filename in types)
    for path in tree()[0]:
        name = "/".join(path)
        pages.add(name + "/README.md")
        if (NAV / name / "CATALOGUE.md").is_file():
            pages.add(name + "/CATALOGUE.md")
    pages.update(p + "/README.md" for p in definitions())
    pages.update(["atlas/README.md", "atlas/index.html"])
    for field in FIELDS:
        directory = "atlas/" + field + "/"
        pages.add(directory + "README.md")
        listing = (NAV / directory / "README.md").read_text(encoding="utf8")
        leaves = set(re.findall(r"\]\((\d+\.md)#group-\d+\)", listing))
        if not leaves:
            raise ValueError("Empty atlas index " + field)
        pages.update(directory + n for n in leaves)
    return pages


def generated(name, text):
    stripped = text.strip()
    for flag in (
        "block-examples",
        "pattern-examples",
        "catalogue-blocks",
        "atlas-category",
        "oomp-modules",
    ):
        if stripped.startswith(f"<!-- {flag}:start -->") and stripped.endswith(
            f"<!-- {flag}:end -->"
        ):
            return True
    if name.startswith("oomp/"):
        return stripped.endswith(
            "Generated from the populated OOMP taxonomy by Roboclick and Jinja."
        )
    if name.startswith(HEADER + "by_function/"):
        return (
            "[All header functions](../BY_FUNCTION.md)" in text
            and "| Signal access |" in text
        )
    if name.startswith("atlas/"):
        return (
            "[All groups](README.md)" in text and '<a id="group-' in text
        ) or "[Atlas](../README.md) · [Search](../index.html)" in text
    return False


def leaves(nav):
    for current, dirs, files in os.walk(nav, topdown=True, followlinks=False):
        folder = Path(current)
        for name in list(dirs):
            p = folder / name
            if p.is_symlink() or getattr(p, "is_junction", lambda: False)():
                dirs.remove(name)
        yield folder, [folder / name for name in files]


def reconcile(project_pages):
    return prune(NAV, ARCHIVE, required(project_pages))


def prune(nav, archive, expected):
    nav = nav.resolve(strict=True)
    archive = archive.resolve()
    if archive.is_relative_to(nav):
        raise ValueError("Archive must be outside navigation")
    files = {}
    folders = []
    for folder, paths in leaves(nav):
        folders.append(folder)
        for p in paths:
            if not p.is_symlink():
                files[p.relative_to(nav).as_posix()] = p
    missing = expected - files.keys()
    if missing:
        raise ValueError(
            ("Navigation generator omitted pages", len(missing), sorted(missing)[:8])
        )

    def read(name):
        raw = files[name].read_bytes()
        text = raw.decode("utf-8-sig")
        if not text.strip():
            raise ValueError("Empty published page " + name)
        if name not in expected and generated(name, text):
            return name, digest(raw), set()
        targets = set()
        for a, b in LINK.findall(text):
            target = (a or b).strip().split("#", 1)[0].split("?", 1)[0]
            if not target or re.match(r"^(https?:|mailto:|data:|//)", target, re.I):
                continue
            dest = Path(os.path.abspath(files[name].parent / unquote(target)))
            if not dest.is_relative_to(nav.parent):
                raise ValueError(("Path escapes checkout", name, target))
            targets.add(dest)
        return name, None, targets

    candidates = {}
    targets = {}
    with ThreadPoolExecutor(8) as pool:
        for name, sha, links in pool.map(
            read, sorted(n for n in files if n.endswith(".md"))
        ):
            if sha:
                candidates[name] = sha
            for p in links:
                targets.setdefault(p, name)
        removing = {files[n] for n in candidates}
        checks = sorted(targets)
        broken = [
            (targets[p], str(p))
            for p, ok in zip(
                checks,
                pool.map(lambda p: p not in removing and p.exists(), checks),
                strict=True,
            )
            if not ok
        ]
    if broken:
        raise ValueError(("Broken navigation links", len(broken), broken[:8]))
    dest = archive / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    if candidates:
        print("Archiving", len(candidates), "superseded pages under", dest, flush=True)
        publish(
            dest / "manifest.json",
            json.dumps(candidates, sort_keys=True, indent=2) + "\n",
        )
        for name, sha in candidates.items():
            path = files[name]
            target = dest / name
            if (
                not path.resolve().is_relative_to(nav)
                or not target.resolve().is_relative_to(dest)
                or target.exists()
                or digest(path.read_bytes()) != sha
            ):
                raise ValueError("Unsafe or changed source " + name)
            target.parent.mkdir(exist_ok=True, parents=True)
            path.rename(target)
    count = 0
    for folder in reversed(folders):
        if (
            folder != nav
            and not any(folder.iterdir())
            and folder.resolve().is_relative_to(nav)
        ):
            folder.rmdir()
            count += 1
    print(
        len(expected),
        "current pages,",
        len(targets),
        "local link targets,",
        len(candidates),
        "archived,",
        count,
        "empty directories removed",
        flush=True,
    )
    return candidates


if __name__ == "__main__":
    from action_generate_navigation import generate

    generate(shared=False)
