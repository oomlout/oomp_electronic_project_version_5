"""One portable GitHub project definition per OOMP ID."""
from pathlib import Path
import re
import os
import tempfile
from urllib.parse import urlsplit

import yaml


def read(path):
    raw = path.read_bytes()
    if path.name == "working.yaml":
        raw = raw.split(b"# BEGIN generated CAD (", 1)[0]
    return yaml.load(raw, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}


def save(path, data):
    raw = yaml.dump(data, Dumper=getattr(yaml, "CSafeDumper", yaml.SafeDumper),
                    sort_keys=False, allow_unicode=True, width=110).encode()
    if path.exists() and path.read_bytes() == raw:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        stream.write(raw)
    os.replace(stream.name, path)


def identifier(data):
    name = "_".join(str(data[f"taxonomy_{i}"]) for i in range(1, 16) if data.get(f"taxonomy_{i}"))
    if not re.fullmatch("oomp_project_github_[a-z0-9_]+", name):
        raise ValueError(f"Invalid project taxonomy: {name}")
    return name


def definition_path(root, key):
    return root / "config/part_details" / key / "working.yaml"


def definition_files(directory):
    directory = Path(directory)
    records = sorted(directory.glob("part_details/*/working.yaml"))
    # Group files remain readable in old checkouts and in migration fixtures.
    return records or sorted(directory.glob("*/*.yaml"))


def read_group(path):
    """Adapt a single record to the inventory/harvest API without storing a second definition."""
    data = read(path)
    if path.parent.parent.name != "part_details":
        return data
    if path.parent.name != identifier(data):
        raise ValueError(f"{path}: folder and taxonomy differ")
    owner = urlsplit(data["project_github_url"]).path.strip("/").split("/")[0]
    version = {k.removeprefix("project_"):v for k,v in data.items() if k.startswith("project_")}
    version.update({k:v for k,v in data.items() if k.startswith("project_file_")})
    version["_definition"] = data
    return dict(github_user=owner, projects=[dict(github_repository=data["project_github_repository"],
                github_url=data["project_github_url"], repository_url=data["project_git_url"], versions=[version])])


def create(directory, option):
    path = Path(directory)/"part_details"/identifier(option)/"working.yaml"
    if path.exists():
        raise FileExistsError(path)
    save(path, option)
    return path


def update_inputs(path, changes):
    """Patch top-level mappings, leaving other YAML, comments and CAD intact."""
    raw = path.read_bytes()
    head,marker,tail = raw.partition(b"# BEGIN generated CAD (")
    text = head.decode("utf-8")
    expected = dict(read(path), **changes)
    for key,value in changes.items():
        block = yaml.safe_dump({key:value}, sort_keys=False, allow_unicode=True, width=110)
        pattern = rf"(?ms)^{re.escape(key)}:.*?(?=^[A-Za-z_][A-Za-z0-9_]*:|^#|\Z)"
        if re.search(pattern,text):
            text = re.sub(pattern,lambda _:block,text,count=1)
        else:
            text = text.rstrip()+"\n"+block
    if yaml.safe_load(text)!=expected or path.read_bytes()!=raw:
        raise ValueError(f"Cannot update source fields safely: {path}")
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as out:
        out.write(text.rstrip().encode()+b"\n\n"+marker+tail)
    os.replace(out.name,path)
