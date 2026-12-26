"""Convert grouped and historical definitions without touching generated boards."""
from pathlib import Path
import shutil
from tempfile import TemporaryDirectory
from hashlib import sha256

from boards.definitions.working import read, create, identifier


def migrate(root, options, destination, keys=None):
    source = root / "parts"
    holders = read(root/"config/holders.yaml")
    if (destination/"part_details").exists():
        raise FileExistsError(destination/"part_details")
    destination.mkdir(parents=True, exist_ok=True)
    count = files = 0
    with TemporaryDirectory(dir=destination) as tmp:
        for option in options:
            key = identifier(option)
            if keys and key not in keys:
                continue
            original = source/key/"oomp_normalized/original"
            manifest = read(original/"source_manifest.yaml")
            record = dict(option)
            record["source"] = {"format":manifest["format"], "folder":"original",
                                "files":[row["path"] for row in manifest["files"]],
                                "warnings":manifest.get("warnings", [])}
            if key in holders:
                record["holder_id"] = holders[key]
            path = create(tmp, record)
            if read(path) != record:
                raise ValueError(f"YAML round trip failed for {key}")
            out = path.parent/"original"
            shutil.copytree(original, out)
            for asset in original.rglob("*"):
                if asset.is_file():
                    copied = out/asset.relative_to(original)
                    if sha256(asset.read_bytes()).digest() != sha256(copied.read_bytes()).digest():
                        raise ValueError(f"Copy mismatch: {asset}")
                    files += 1
            for row in manifest["files"]:
                if not (out/row["path"]).is_file():
                    raise FileNotFoundError(out/row["path"])
            count += 1
            if count % 100 == 0:
                print(f"Verified {count} definitions and {files} source files", flush=True)
        expected = keys or {folder.name for folder in source.glob("oomp_project_*")}
        produced = {path.name for path in (Path(tmp)/"part_details").iterdir()}
        if expected != produced:
            raise ValueError(f"Source inventory differs: {expected ^ produced}")
        (Path(tmp)/"part_details").rename(destination/"part_details")
    print(f"Verified {count} definitions and {files} source files", flush=True)


def main():
    import argparse
    from project_config import ROOT
    from working_oomp_populate_project import main as populate
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sample", nargs="+", help="Test IDs in a temporary directory")
    args = parser.parse_args()
    options = []
    populate(options=options)
    if args.sample:
        with TemporaryDirectory() as temp:
            migrate(ROOT, options, Path(temp), set(args.sample))
    else:
        migrate(ROOT, options, ROOT/"config")


if __name__ == "__main__":
    main()
