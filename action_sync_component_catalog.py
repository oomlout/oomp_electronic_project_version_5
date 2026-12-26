"""Prepare the selected read-only library and compile a project-local matching index."""
import hashlib
import json
import os
from functools import lru_cache
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from component_taxonomy import package_token
from project_config import COMPONENT_INDEX, ensure_components


def compile_index(parts, target):
    """Hash the live metadata once per run. Only parse new or changed records."""
    if target.resolve().is_relative_to(parts.resolve().parent):
        raise ValueError("Component indexes must be outside the electronics checkout")
    try:
        old = json.loads(target.read_bytes())
    except (FileNotFoundError, ValueError):
        old = {}
    if not isinstance(old, dict) or old.get("schema_version") != 2:
        old = {}
    prior = {row["oomp_id"]: row for row in old.get("generic_parts", [])}
    hashes = {}
    generic = []
    for directory in sorted(parts.iterdir()):
        if not directory.name.startswith(("electronic_", "mechanical_")):
            continue
        path = directory / "working.yaml"
        if not path.is_file():
            continue
        identifier = directory.name
        raw = path.read_bytes()
        hashes[identifier] = hashlib.sha256(raw).hexdigest()
        if not identifier.startswith("electronic_"):
            continue
        if old.get("hashes", {}).get(identifier) == hashes[identifier]:
            if identifier in prior:
                generic.append(prior[identifier])
            continue
        # Generated OOMP YAML uses literal field names. Avoid parsing descriptions
        # and drawing data when the record only contributes an ID and checksum.
        if b"generic_match" not in raw and b"\0" not in raw:
            continue
        metadata = yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
        if metadata.get("generic_match"):
            generic.append({"oomp_id": identifier, "kind": metadata.get("taxonomy_2", ""),
                            "package": package_token(metadata), "rules": metadata["generic_match"]})
    if not parts.is_dir():
        raise FileNotFoundError(f"Component checkout disappeared while indexing {parts}. Restart the action.")
    if not hashes:
        raise ValueError(f"No OOMP component records in {parts}")
    index = {"schema_version": 2, "part_ids": list(hashes), "generic_parts": generic, "hashes": hashes}
    if index != old:
        target.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=target.parent, delete=False) as stream:
            temporary = Path(stream.name)
            stream.write((json.dumps(index, sort_keys=True, indent=2) + "\n").encode())
        try:
            os.replace(temporary, target)
        finally:
            temporary.unlink(missing_ok=True)
    return index


def batch_token(parts, data):
    return hashlib.sha256(os.fsencode(parts) + b"\0" + data).hexdigest()


@lru_cache(maxsize=1)
def matching_index():
    parts = ensure_components()
    expected = os.environ.get("OOMP_PROJECT_BATCH_INDEX")
    if expected:
        # Full/setup queues launch separate Python processes for each board.
        data = COMPONENT_INDEX.read_bytes()
        if batch_token(parts, data) != expected:
            raise RuntimeError("The OOMP checkout or matching index changed. Restart the board queue.")
        return json.loads(data)
    return compile_index(parts, COMPONENT_INDEX)


def main():
    import argparse
    from action_generate import attach_batch_console
    attach_batch_console()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", action="store_true", help="Print the index fingerprint for a multi-board queue")
    args = parser.parse_args()
    print("Reading OOMP components from", ensure_components(), flush=True)
    index = matching_index()
    print(f"Indexed {len(index['part_ids'])} components and {len(index['generic_parts'])} generic rules")
    print("Project index:", COMPONENT_INDEX)
    if args.batch:
        print(batch_token(ensure_components(), COMPONENT_INDEX.read_bytes()))


if __name__ == "__main__":
    main()
