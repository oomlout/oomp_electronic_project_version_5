"""Read-only check of the source and publication hashes used by the full publisher."""
import argparse
import json
from collections import Counter
import shutil

from boards.definitions.sources.working import checksum
from boards.definitions.working import read
from boards.ingestion.publish.resume.working import recorded_inputs
from boards.ingestion.sources.working import verify


def check_files(board, manifest):
    base = board / "oomp_normalized"
    original = base / "original"
    saved = json.loads((board / "data_not_in_git/published_sha256.json").read_bytes())
    if read(original / "source_manifest.yaml") != manifest:
        raise ValueError("Published source manifest differs from the configuration")
    verify(original, manifest)
    if saved.get("conversion_inputs") != recorded_inputs(base):
        raise ValueError("Conversion receipt differs from the current source manifest")
    groups = {}
    changes = []
    for name in ("original_converted", "oomp", "presentation"):
        folder = base / name
        previous = saved.get(name)
        if not isinstance(previous,dict) or not previous:
            raise ValueError(f"Missing {name} hashes")
        paths = {p.relative_to(folder).as_posix():p for p in folder.rglob("*") if p.is_file()}
        size = 0
        for relative in sorted(set(previous) | set(paths)):
            path = paths.get(relative)
            if path is None:
                changes.append(f"missing {name}/{relative}")
                continue
            if path.is_symlink() or not path.resolve().is_relative_to(folder.resolve()):
                raise ValueError(f"External file in {name}/{relative}")
            size += path.stat().st_size
            if relative not in previous:
                changes.append(f"unrecorded {name}/{relative}")
            elif checksum(path) != previous[relative]:
                changes.append(f"changed {name}/{relative}")
        groups[name] = size
    if checksum(board / "README.md") != saved.get("README.md"):
        changes.append("changed README.md")
    return groups, changes


def audit(keys, revisions, root):
    from boards.ingestion.publish.working import verified_input
    issues, sizes = {}, Counter()
    checked = 0
    for key in keys:
        try:
            if key not in revisions:
                raise ValueError("No completed reference receipt for this board")
            path, _ = verified_input(key, revisions[key])
            manifest = read(path.parent / "original/source_manifest.yaml")
            groups, changes = check_files(root / "parts" / key, manifest)
            checked += 1
            sizes.update(groups)
            if changes:
                issues[key] = changes
        except (OSError, KeyError, TypeError, ValueError) as exc:
            issues[key] = [str(exc)]
    return dict(selected=len(keys), checked=checked, bytes=dict(sizes),
                free_bytes=shutil.disk_usage(root).free, issues=issues)


def main():
    from boards.ingestion.publish.working import completed, ROOT
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="*", help="By default check all completed reference builds")
    args = parser.parse_args()
    ready = completed()
    report = audit(list(dict.fromkeys(args.ids or ready)), ready, ROOT)
    print(json.dumps(report,indent=2))
    return int(bool(report["issues"]) or not report["checked"])


if __name__ == "__main__":
    raise SystemExit(main())
