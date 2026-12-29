"""Publish the technical hierarchy. Example numbers own the provenance links."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from .working import (
    ROOT,
    CAT,
    PARTS,
    MAKERS,
    NAV,
    WORK,
    NUMBERS,
    canonical,
    clean,
    dataset,
    link,
    md,
    title,
    uid,
    write,
    read_json,
    require,
)


def branches(data):
    hits, paths, families, children, direct, nums = data
    legacy = {}
    for k, path in paths.items():
        for j in range(len(canonical(path)) + 1, len(path) + 1):
            legacy[path[:j]] = nums[k] if j == len(path) else uid(canonical(path))
    return legacy


def directory(data, path, connectors=None, pages=None):
    from ..connectors.navigation import section

    hits, paths, families, children, direct, nums = data
    key = uid(path)
    folder = NAV.joinpath(*path)
    if key in families:
        base = PARTS / key
        lines = [
            "# " + ("Functional blocks" if len(path) == 1 else title(path[-1])),
            "",
        ]
        lines += [
            " / ".join(
                f"[{name}]({link(folder, NAV.joinpath(*path[: i + 1], 'README.md'))})"
                for i, name in enumerate(path)
            ),
            "",
            f"[Part record]({link(folder, base / 'README.md')}) · [Browse by function]({link(folder, ROOT / 'docs/functional_blocks/README.md')})",
            "",
        ]
        if key == "functional_block_connector_header":
            lines += ["[Header functions and pins](BY_FUNCTION.md)", ""]
        if connectors and path in connectors[0]:
            lines += section(connectors, path, True, pages)
        if direct.get(key):
            examples = direct[key]
            lines.extend(
                [
                    f"## [Examples · {len(examples):,}]({link(folder, base / 'example/README.md')})",
                    "",
                ]
            )
            for name in examples[:6]:
                h = hits[name][0]
                lines.append(
                    f"- [{nums[name].split('/')[-1]}]({link(folder, PARTS / nums[name] / 'README.md')}) · {clean(h['title'])} · {h['block']}"
                )
            lines.append("")
        if children.get(key):
            lines.extend(["## More specific functions", ""])
            for child in sorted(children[key]):
                part = families[child][-1]
                lines.append(f"- [{title(part)}]({part}/README.md)")
    elif connectors and path in connectors[0]:
        lines = section(connectors, path, False, pages)
    else:
        lines = [
            "# Superseded example",
            "",
            f"Previous ID · \x60{key}\x60",
            "",
            f"[Historical record]({link(folder, CAT / 'superseded.json')}) · [Functional blocks]({link(folder, NAV / 'functional_block/README.md')})",
        ]
    return md("\n".join(lines))


def navigation(data, dest=NAV, check=False, *, selected=None, workers=10):
    from ..connectors.navigation import index

    connectors = index(data)
    # Historic proposals remain in superseded.json, outside the live hierarchy.
    paths = set(data[2].values()) | set(connectors[0])
    require(
        all(MAKERS.isdisjoint(p) for p in paths), "maker inside technical navigation"
    )
    names = (
        read_json(WORK / "old_nav.json") if (WORK / "old_nav.json").is_file() else []
    )
    catalogues = {
        tuple(Path(n).parts[:-1]) for n in names if n.endswith("/CATALOGUE.md")
    }
    catalogues.add(("functional_block",))

    def output(path):
        pages = {}
        text = directory(data, path, connectors, pages)
        base = dest.joinpath(*path)
        n = write(base / "README.md", text, check)
        for name, lines in pages.items():
            n += write(base / name, md("\n".join(lines)), check)
        if path in catalogues or (base / "CATALOGUE.md").is_file():
            n += write(base / "CATALOGUE.md", text, check)
        return n

    if selected is not None:
        require(set(selected) <= paths, "Missing navigation path")
        paths = set(selected)
    with ThreadPoolExecutor(workers) as pool:
        total = 0
        for i, n in enumerate(pool.map(output, sorted(paths)), 1):
            total += n
            if i % 5000 == 0:
                print(i, "navigation pages", flush=True)
    print(total, "navigation files changed", flush=True)
    return total


if __name__ == "__main__":
    import argparse, subprocess, shutil, json

    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["prepare", "build", "check"])
    action = parser.parse_args().action
    if action == "prepare":
        source = NAV / "functional_block"
        names = (
            subprocess.check_output(
                ["git", "ls-files", "-z", "navigation/functional_block"], cwd=ROOT
            )
            .decode()
            .strip("\0")
            .split("\0")
        )
        names = [n.removeprefix("navigation/") for n in names]
        write(WORK / "old_nav.json", json.dumps(names))
        for name in names:
            if MAKERS.isdisjoint(Path(name).parts) and Path(name).name not in (
                "README.md",
                "CATALOGUE.md",
            ):
                dest = WORK / "nav" / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(NAV / name, dest)
        navigation(dataset(), WORK / "nav")
        write(WORK / "nav.done", "prepared")
    else:
        require(NUMBERS.is_file(), "run migration first")
        navigation(dataset(), check=action == "check")
