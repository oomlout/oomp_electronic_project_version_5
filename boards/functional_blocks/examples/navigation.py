"""Canonical navigation plus inbound compatibility pages for historical URLs."""

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from .working import (
    ROOT,
    CAT,
    PARTS,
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


def directory(data, path, legacy):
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
    elif path in legacy:
        rel = legacy[path]
        dest = PARTS / rel
        parent = rel.split("/")[0]
        lines = [
            "# " + title(parent.removeprefix("functional_block_")),
            "",
            f"[Parent function]({link(folder, PARTS / parent / 'README.md')}) · [All examples]({link(folder, PARTS / parent / 'example/README.md')})",
            "",
        ]
        if key in hits:
            entry = hits[key][0]
            lines += [
                f"[{dest.name} · {clean(entry['title'])}]({link(folder, dest / 'README.md')})",
                "",
            ]
        lines += ["Former path · " + f"\x60{key}\x60"]
    else:
        lines = [
            "# Superseded example",
            "",
            f"Previous ID · \x60{key}\x60",
            "",
            f"[Historical record]({link(folder, CAT / 'superseded.json')}) · [Functional blocks]({link(folder, NAV / 'functional_block/README.md')})",
        ]
    return md("\n".join(lines))


def navigation(data, dest=NAV, check=False):
    legacy = branches(data)
    retired = {
        tuple(r["path"])
        for r in read_json(CAT / "superseded.json").values()
        if r["path"][0] == "functional_block"
    }
    paths = set(data[2].values()) | set(legacy) | retired
    names = (
        read_json(WORK / "old_nav.json") if (WORK / "old_nav.json").is_file() else []
    )
    catalogues = {
        tuple(Path(n).parts[:-1]) for n in names if n.endswith("/CATALOGUE.md")
    }
    catalogues.add(("functional_block",))

    def output(path):
        text = directory(data, path, legacy)
        base = dest.joinpath(*path)
        n = write(base / "README.md", text, check)
        if path in catalogues or (base / "CATALOGUE.md").is_file():
            n += write(base / "CATALOGUE.md", text, check)
        return n

    with ThreadPoolExecutor(10) as pool:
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
            if (
                Path(name).name not in ("README.md", "CATALOGUE.md")
                or name
                == "functional_block/communication/usb/filter/sparkfun/README.md"
            ):
                dest = WORK / "nav" / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(NAV / name, dest)
        navigation(dataset(), WORK / "nav")
        write(WORK / "nav.done", "prepared")
    else:
        require(NUMBERS.is_file(), "run migration first")
        navigation(dataset(), check=action == "check")
