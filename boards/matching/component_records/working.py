"""One YAML record per populated reference, with project-local shared definitions."""
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile

import yaml

from kicad_agents.oomp_matching_agent import component_fields

FORMAT = "component-yaml-v1"
NAME = re.compile(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*\.yaml")
LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


class Dumper(getattr(yaml, "CSafeDumper", yaml.SafeDumper)):
    def ignore_aliases(self, data):
        return True


class Source(str):
    """Preserve the complete library snapshot, including any comments."""


Dumper.add_representer(Source, lambda d, text: d.represent_scalar("tag:yaml.org,2002:str", str(text), style="|"))


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def _filename(reference, used):
    stem = re.sub(r"[^a-zA-Z0-9_.-]+", "_", reference).strip(".") or "unnamed_component"
    if re.match(r"(?i)^(?:con|aux|nul|prn|com[1-9]|lpt[1-9])(?:\.|$)", stem):
        stem = "_" + stem
    stem = stem[:100]
    name = stem + ".yaml"
    i = 1
    while name.casefold() in used:
        i += 1
        name = f"{stem}_{i}.yaml"
    used.add(name.casefold())
    return name


def _path(folder, name):
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError(f"Invalid component filename {name!r}")
    path = folder / name
    if path.is_symlink() or path.resolve() != path.absolute():
        raise ValueError(f"Indirect component path {path}")
    return path


def _identity(component):
    """Match identity is separate from instance evidence, including manufacturer variants."""
    fields = component_fields(component)
    fields.pop("reference")
    pcb = component.get("pcb") or {}
    match = component["oomp"]
    part = match.get("oomp_id") or ""
    confirmed = match.get("status") == "matched" and part and match.get("accepted", True)
    same_design = (match.get("status") == "unmatched" and not part and fields["value"]
                   and fields["footprint"] and fields["library_id"] and not match.get("candidates"))
    if not (confirmed or same_design):
        return None
    return (part, component.get("item_type"), tuple(fields.items()), pcb.get("library_id"),
            pcb.get("value"), tuple(pad.get("number") for pad in pcb.get("pads", [])))


def _split(component):
    # Share only footprint-local measurements. Placed bounds, pin/pad lists, nets,
    # reference, properties, match decisions and all coordinates stay on the instance.
    instance = dict(component)
    shared = {}
    pcb = component.get("pcb")
    if pcb and isinstance(pcb.get("size"), dict):
        size = pcb["size"]
        shared = {k: v for k, v in size.items() if k.endswith("_local")}
        instance["pcb"] = dict(pcb, size={k: v for k, v in size.items() if k not in shared})
    return instance, shared


def read_component(path):
    """Resolve one sibling only. A changed, chained or wrong parent must never silently match."""
    path = Path(path)
    record = yaml.load(_path(path.parent, path.name).read_bytes(), Loader=LOADER)
    if "inherits" in record:
        parent = _path(path.parent, record.pop("inherits"))
        raw = parent.read_bytes()
        if _digest(raw) != record.pop("parent_sha256"):
            raise ValueError(f"Changed component parent {parent}")
        base = yaml.load(raw, Loader=LOADER)
        if ("inherits" in base or "definition" in record or _identity(record) is None
                or _identity(record) != _identity(base)):
            raise ValueError(f"Incompatible component parent {parent}")
        record["definition"] = base["definition"]
    definition = record.pop("definition")
    if definition["local_measurements"]:
        record["pcb"]["size"].update(definition["local_measurements"])
    if "oomp_working_yaml" in definition:
        record["oomp_working_yaml"] = definition["oomp_working_yaml"]
    return record


def _publish(path, raw, previous):
    if path.exists():
        existing = path.read_bytes()
        if existing == raw:
            return
        if previous != _digest(existing):
            raise ValueError(f"Preserving locally edited component {path}")
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(raw)
    try:
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)


def write_components(output, components, part_index):
    folder = output / "components"
    if folder.resolve() != folder.absolute():
        raise ValueError("Indirect components folder")
    folder.mkdir(parents=True, exist_ok=True)
    manifest = output / "generated_manifest.json"
    previous = json.loads(manifest.read_bytes()) if manifest.exists() else {}
    old = previous.get("component_files", {}) if previous.get("format") == FORMAT else {}
    files, parents, snapshots, used = {}, {}, {}, set()

    def order(item):
        return [int(s) if s.isdigit() else s.casefold() for s in re.split(r"([0-9]+)", item["reference"])]

    for component in sorted(components, key=order):
        if component["oomp"].get("status") == "not_applicable":
            continue
        name = _filename(component["reference"], used)
        component.pop("generated_directory", None)
        component["generated_file"] = "components/" + name
        instance, measurements = _split(component)
        identity = _identity(component)
        # No implicit type conversions or near matches when sharing local geometry.
        has_definition = measurements or component["oomp"].get("oomp_id") in part_index.by_id
        key = (identity, json.dumps(measurements, sort_keys=True)) if identity and has_definition else None
        record = {"reference": component["reference"]}
        if key is not None and key in parents:
            parent = parents[key]
            record.update(inherits=parent, parent_sha256=files[parent])
        else:
            definition = {"local_measurements": measurements}
            part = component["oomp"].get("oomp_id")
            if part and part in part_index.by_id:
                if part not in snapshots:
                    source = Path(part_index.by_id[part]["working_yaml"])
                    snapshots[part] = Source(source.read_bytes().decode("utf-8"))
                definition["oomp_working_yaml"] = snapshots[part]
            record["definition"] = definition
            if key is not None:
                parents[key] = name
        record.update(instance)
        raw = yaml.dump(record, Dumper=Dumper, allow_unicode=True, sort_keys=False, width=120).encode()
        _publish(_path(folder, name), raw, old.get(name))
        files[name] = _digest(raw)

    for name in old.keys() - files.keys():
        path = _path(folder, name)
        if name.casefold() not in used and path.is_file() and _digest(path.read_bytes()) == old[name]:
            path.unlink()
    metadata = {"generated_by": "kicad_agents.kicad_processing_agent",
                "format": FORMAT, "component_files": files}
    _publish(manifest, (json.dumps(metadata, indent=2) + "\n").encode(),
             _digest(manifest.read_bytes()) if manifest.exists() else None)
