"""Install the staged catalogue by same-volume renames. The original folders stay in local storage."""

from concurrent.futures import ThreadPoolExecutor
import shutil, os, subprocess
from .working import (
    ROOT,
    CAT,
    WORK,
    PARTS,
    NAV,
    NUMBERS,
    read_json,
    write,
    encode,
    dataset,
    require,
    uid,
    summary,
    read,
    PILOT,
)
from .navigation import branches

OLD = WORK / "previous_parts"
STAGED = WORK / "new"
STAGED_NAV = WORK / "nav/functional_block"
PREV_NAV = WORK / "previous_navigation"
STARTED = WORK / "install.json"


def transfer(src, dst):
    # Resolve before every move, including resumed installations.
    require(src.is_relative_to(ROOT) and dst.is_relative_to(ROOT), src)
    if dst.exists():
        require(not src.exists(), f"conflict {src} -> {dst}")
        return
    require(
        src.is_dir() and src.resolve() == src and dst.parent.resolve() == dst.parent,
        src,
    )
    src.rename(dst)


def inventory(parent):
    return {
        x.name
        for x in os.scandir(parent)
        if x.name.startswith("functional_block") and x.is_dir(follow_symlinks=False)
    }


def verify_examples(data):
    hits, paths, families, children, direct, nums = data
    require(read_json(WORK / "numbers.json") == nums, "stale registry")
    require(inventory(STAGED) == set(families), "staged families differ")

    def compare(name):
        base = STAGED / nums[name]
        obj = read_json(base / "working.yaml")
        require(
            obj["legacy_id"] == name and obj["parent"] == nums[name].split("/")[0], name
        )
        bindings = {
            (v["board"], v["block"], v["layout"], g["placement"])
            for g in obj["layouts"]
            for v in g["occurrences"]
        }
        require(
            bindings
            == {
                (v["board"], v["block"], v["layout"], v["signatures"]["placement"])
                for v in hits[name]
            },
            name,
        )
        require((base / "README.md").is_file(), base)

    with ThreadPoolExecutor(10) as pool:
        list(pool.map(compare, paths))


def extras(data):
    # Pilot viewers still have existing hosted URLs. Keep the original bytes in their new examples.
    nums = data[-1]
    for name in read(PILOT)["parts"]:
        if name not in nums:
            continue
        source = PARTS / name
        dst = STAGED / nums[name]
        require((source / "index.html").is_file(), source)
        shutil.copyfile(source / "index.html", dst / "index.html")
        if (source / "oomp_normalized").is_dir():
            shutil.copytree(
                source / "oomp_normalized", dst / "oomp_normalized", dirs_exist_ok=True
            )


def install():
    data = dataset()
    kept = set(data[2])
    retired = {
        k
        for k in read_json(CAT / "superseded.json")
        if k.startswith("functional_block")
    }
    original = kept | {uid(k) for k in branches(data)} | retired
    if NUMBERS.is_file():
        require(
            read_json(NUMBERS) == data[-1] and inventory(PARTS) == kept,
            "already installed with changes",
        )
        print("Already installed", summary(data))
        return
    if not STARTED.exists():
        require(
            not NUMBERS.exists() and not OLD.exists() and not PREV_NAV.exists(),
            "existing install",
        )
        require(inventory(PARTS) == original, "unexpected folders")
        require((STAGED_NAV / "README.md").is_file(), "navigation not ready")
        require((WORK / "nav.done").is_file(), "navigation still building")
        for args in (
            [
                "diff",
                "--quiet",
                "HEAD",
                "--",
                "parts/functional_block*",
                "navigation/functional_block",
            ],
            [
                "ls-files",
                "--others",
                "--directory",
                "--",
                "parts/functional_block*",
                "navigation/functional_block",
            ],
        ):
            require(
                not subprocess.check_output(["git", *args], cwd=ROOT),
                "local edits in migration scope",
            )
        extras(data)
        verify_examples(data)
        write(STARTED, encode(summary(data)))
    require(read_json(STARTED) == summary(data), "inventory changed since staging")
    OLD.mkdir(exist_ok=True)

    def backup(name):
        if not (OLD / name).exists():
            transfer(PARTS / name, OLD / name)

    def restore_new(name):
        transfer(STAGED / name, PARTS / name)

    with ThreadPoolExecutor(10) as pool:
        for i, _ in enumerate(pool.map(backup, sorted(original)), 1):
            if i % 5000 == 0:
                print(i, "folders archived", flush=True)
        require(inventory(OLD) == original, "archive inventory")
        list(pool.map(restore_new, sorted(kept)))
    if not PREV_NAV.exists():
        transfer(NAV / "functional_block", PREV_NAV)
    transfer(STAGED_NAV, NAV / "functional_block")
    require(inventory(PARTS) == kept, "unexpected live parts")
    write(NUMBERS, encode(data[-1]))
    print("Installed", summary(data), flush=True)


if __name__ == "__main__":
    install()
