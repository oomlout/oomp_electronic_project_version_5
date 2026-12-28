"""Prepare the selected read-only library and compile a project-local matching index."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from functools import lru_cache
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from boards.matching.working import rules, identity, rule_hash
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
    version = rule_hash(parts)
    if not isinstance(old, dict) or old.get("schema_version") != 3 or old.get("rule_hash") != version:
        old = {}
    prior = {row["oomp_id"]: row for row in old.get("generic_parts", [])}
    targets = {row["oomp_id"] for row in rules()}

    def record(directory):
        path = directory / "working.yaml"
        if not path.is_file():
            return None
        identifier = directory.name
        raw = path.read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        if old.get("hashes", {}).get(identifier) == digest:
            return identifier, digest, prior.get(identifier), old.get("identities", {}).get(identifier)
        generic = details = None
        if identifier.startswith("electronic_") and (
                identifier in targets or b"generic_match" in raw or b"\0" in raw):
            metadata = yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
            if identifier in targets:
                details = identity(metadata, directory)
            if metadata.get("generic_match"):
                generic = {"oomp_id": identifier, "kind": metadata.get("taxonomy_2", ""),
                           "package": package_token(metadata), "rules": metadata["generic_match"]}
        return identifier, digest, generic, details

    hashes, generic, identities = {}, [], {}
    directories = sorted(d for d in parts.iterdir() if d.name.startswith(("electronic_", "mechanical_")))
    # Overlap read-only filesystem latency while preserving deterministic catalogue order.
    with ThreadPoolExecutor(max_workers=8) as pool:
        for item in pool.map(record, directories):
            if item is None:
                continue
            identifier, digest, rule, details = item
            hashes[identifier] = digest
            if rule:
                generic.append(rule)
            if details:
                identities[identifier] = details
    if not parts.is_dir():
        raise FileNotFoundError(f"Component checkout disappeared while indexing {parts}. Restart the action.")
    if not hashes:
        raise ValueError(f"No OOMP component records in {parts}")
    index = {"schema_version": 3, "identities": identities, "rule_hash": version,
             "part_ids": list(hashes), "generic_parts": generic, "hashes": hashes}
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
    print(f"Active intake identities: {len(index['identities'])}")
    print("Project index:", COMPONENT_INDEX)
    if args.batch:
        print(batch_token(ensure_components(), COMPONENT_INDEX.read_bytes()))


if __name__ == "__main__":
    main()
