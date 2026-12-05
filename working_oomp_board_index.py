"""Read the existing PCB inventory, including boards kept only as saved parts."""
from pathlib import Path, PurePosixPath
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
from urllib.parse import unquote
import re

from board_catalog import definition_files
import yaml


def excluded_pcb_source(*values):
    """Recognize obsolete copies and manufacturing artifacts in CAD paths and refs."""
    for value in values:
        name = unquote(str(value)).replace("\\", "/")
        name = re.sub(r"([a-z])([A-Z])", r"\1 \2", name).casefold()
        if re.search(r"(?:archiv(?:e[ds]?|ing)|back[\s_.-]*ups?|autosav(?:e[ds]?)|\.bak(?:\d+)?\b)", name):
            return True
        if re.search(r"(?:^|[^a-z0-9])(?:old|obsolete|deprecated|legacy|copy|copies|gerbers?|production|panels?|jigs?)(?:$|[^a-z0-9])", name):
            return True
    return False


def source_key(owner, repository, path):
    path = PurePosixPath(str(path).strip().replace("\\", "/"))
    if path.suffix.lower() in (".brd", ".kicad_pcb"):
        path = path.with_suffix("")
    return str(owner).casefold(), str(repository).casefold(), str(path)


def product_key(provider, product_id):
    return str(provider).strip().casefold(), str(product_id).strip().casefold()


def working_board_index(**kwargs):
    root = Path(kwargs["root"])
    inventory_path = root / "report/adafruit_sparkfun_pcb_projects_last_updated.yaml"
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    inventory = {}
    declared = set()
    saved = {}
    products = {}
    urls = {}
    product_sources = {}
    progress = kwargs.get("progress")
    for path in definition_files(root / "config"):
        group = yaml.load(path.read_bytes(), Loader=loader)
        for repo in group["projects"]:
            for version in repo["versions"]:
                stem = version.get("project_file_path") or str(PurePosixPath(
                    version.get("project_file_folder", ""), version.get("project_file_basename", "")))
                key = source_key(group["github_user"], repo["github_repository"], stem)
                declared.add(key)
                for product in version.get("products", []):
                    identity = product_key(product["provider"], product["product_id"])
                    products[identity] = dict(product, populated=False)
                    urls[product["product_url"]] = products[identity]
                    product_sources.setdefault(identity, set()).add(key)
    if inventory_path.is_file():
        inventory_data = yaml.load(inventory_path.read_bytes(), Loader=loader)
        for repo in inventory_data["repositories"]:
            for path in repo.get("pcb_sources", []):
                key = source_key(repo["organization"], repo["name"], path)
                inventory[key] = repo["status"]
    # Prefer the original populate definition when both saved copies exist.
    # Read both copies for product links that may only exist in the part.
    paths = []
    for directory in ("parts_source", "parts"):
        paths.extend(part / "working.yaml" for part in sorted((root / directory).glob("oomp_project_*")))

    def read_saved(path):
        try:
            return yaml.load(path.read_bytes(), Loader=loader) or {}
        except FileNotFoundError:
            return {}

    with ThreadPoolExecutor(max_workers=8) as readers:
        for number, (path, record) in enumerate(zip(paths, readers.map(read_saved, paths)), 1):
            if progress and (number % 250 == 0 or number == len(paths)):
                progress("index.progress", "Checking saved board metadata", files_read=number, total=len(paths))
            identifier = path.parent.name
            repo = record.get("project_github_repository")
            owner = record.get("project_github_user")
            upstream = urlsplit(record.get("project_github_url", "")).path.strip("/").split("/")
            if len(upstream) == 2:
                owner, repo = upstream
            stem = record.get("project_file_path") or (str(PurePosixPath(
                record.get("project_file_folder", ""), record["project_file_basename"])) if record.get("project_file_basename") else "")
            if not (repo and owner and stem):
                continue
            key = source_key(owner, repo, stem)
            versions = saved.setdefault(key, {})
            versions.setdefault(identifier, path)
            for product in record.get("project_products", []):
                identity = product_key(product["provider"], product["product_id"])
                products[identity] = dict(product, populated=True)
                urls[product["product_url"]] = products[identity]
                product_sources.setdefault(identity, set()).add(key)
    return dict(inventory=inventory, declared=declared, saved=saved, products=products, urls=urls,
                product_sources=product_sources)
