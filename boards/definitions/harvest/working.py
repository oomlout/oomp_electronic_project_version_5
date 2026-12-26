"""Attach accepted vendor products by PCB path while preserving reviewed board IDs."""
from pathlib import Path, PurePosixPath
import re

import yaml
from board_catalog import CONFIG_DIR as PROJECT_DATA_DIRECTORY
from boards.definitions.github.working import _normalise_version
from working_oomp_board_index import excluded_pcb_source, product_key, source_key, working_board_index


def _select_active_version(versions):
    """Keep the historic behaviour: current wins, otherwise newest wins."""
    if not versions:
        return {"version": "current", "git_ref": "main"}
    current_versions = [
        details for details in versions
        if str(details.get("version", "current")).strip().lower() == "current"
    ]
    if current_versions:
        return current_versions[0]
    ranked = []
    for details in versions:
        digits = [int(part) for part in re.findall(r"\d+", str(details.get("version", "")))]
        ranked.append((digits, details))
    return max(ranked, key=lambda item: item[0] or [0])[1]


def _collapse_historical_versions(versions):
    labels = [str(details.get("version", "current")).strip() for details in versions]
    return list(versions) if len(set(labels)) <= 1 else [_select_active_version(versions)]


def working_attach_product(products, product):
    identity = product_key(product["provider"], product["product_id"])
    for position, other in enumerate(products):
        if product_key(other["provider"], other["product_id"]) == identity:
            products[position] = product
            return
    products.append(product)


def working_harvested_projects(**kwargs):
    """Join saved vendor records to curated definitions by actual PCB path."""
    projects = kwargs["projects"]
    data_directory = Path(kwargs.get("data_directory", PROJECT_DATA_DIRECTORY))
    by_source = {}
    seen_products = {}
    historical = kwargs.get("historical", {})
    paths = sorted((data_directory / "harvested").glob("*/*.yaml"))
    if not paths:
        return
    index = kwargs.get("board_index")
    if index is None:
        index = working_board_index(root=data_directory.parent)
    for project in projects:
        for version in _collapse_historical_versions(project["versions"]):
            key = source_key(project["github_user"], project["github_repository"], version["project_file_path"])
            if key in by_source and version.get("version", "current") != "current":
                continue
            by_source[key] = version
    for path in paths:
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        if isinstance(record, dict) and record.get("pcb_match", {}).get("status", "accepted") != "accepted":
            continue
        try:
            project = record["project"]
            owner = project["github_user"]
            repo = project["github_repository"]
            version = _normalise_version(project["version"], path)
            if excluded_pcb_source(repo, version.get("git_ref", ""), version["project_file_path"],
                                   version.get("project_file_path_original", ""), version.get("board_url", "")):
                continue
            product = {name: record[name] for name in ("provider", "product_id", "title", "product_url", "board_type")}
            if not all(isinstance(value, str) and value.strip() for value in (*product.values(), owner, repo, version["git_ref"])):
                raise ValueError("empty or non-text product/source field")
            if version.get("source_format") not in ("eagle", "kicad"):
                raise ValueError("unsupported source_format")
            source_path = PurePosixPath(version["project_file_path"])
            if source_path.is_absolute() or ".." in source_path.parts or ":" in str(source_path):
                raise ValueError("project_file_path must be relative to the repository")
        except (TypeError, KeyError, ValueError) as error:
            raise ValueError(f"{path}: invalid harvested product ({error})") from error
        key = source_key(owner, repo, version["project_file_path"])
        identity = product_key(product["provider"], product["product_id"])
        known_sources = index["product_sources"].get(identity)
        if known_sources and key not in known_sources:
            raise ValueError(f"{path}: product {identity} already belongs to another indexed PCB")
        fingerprint = (key, product["product_url"])
        if identity in seen_products:
            if seen_products[identity] != fingerprint:
                raise ValueError(f"{path}: conflicting PCB or product page for {identity}")
            continue
        seen_products[identity] = fingerprint
        if key not in by_source and key in index["saved"]:
            matches = index["saved"][key]
            candidates = [name for name in matches if name.endswith("_current")] or list(matches)
            if len(candidates) == 1:
                name = candidates[0]
                if name not in historical:
                    historical[name] = yaml.safe_load(matches[name].read_bytes())
                products = historical[name].setdefault("project_products", [])
                working_attach_product(products, product)
            continue
        if key not in by_source and (key in index["declared"] or key in index["inventory"] or record.get("existing_board")):
            # Preserve the portable product evidence. The inventory already
            # owns this board, including any pending or intentionally skipped row.
            continue
        if key not in by_source:
            github_url = f"https://github.com/{owner}/{repo}"
            versions = []
            versions.append(version)
            projects.append(dict(github_user=owner, github_repository=repo, github_url=github_url,
                                 repository_url=github_url + ".git", versions=versions))
            by_source[key] = version
        products = by_source[key].setdefault("products", [])
        working_attach_product(products, product)


