"""Populate project parts from user-owned YAML definitions.

Each owner keeps related repositories together in category YAML files.
"""

from pathlib import Path, PurePosixPath
import re

from board_catalog import CONFIG_DIR, definition_files
import yaml
from working_oomp_board_index import excluded_pcb_source, product_key, source_key, working_board_index


PROJECT_DATA_DIRECTORY = CONFIG_DIR
PROJECT_FILE_EXTENSIONS = [".kicad_pcb", ".kicad_sch", ".kicad_pro"]


def _normalize_project_slug(value):
    if value is None:
        return ""
    normalized = str(value).strip()
    normalized = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", normalized)
    normalized = normalized.lower()
    normalized = re.sub(r"[^a-z0-9]+", "_", normalized)
    normalized = re.sub(r"_+", "_", normalized).strip("_")
    return normalized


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


def _normalise_version(version, path):
    """Fill the redundant path fields from the one required source path."""
    details = dict(version)
    source_path = str(details.get("project_file_path", "")).strip().replace("\\", "/")
    folder = str(details.get("project_file_folder", "")).strip().replace("\\", "/")
    basename = str(details.get("project_file_basename", "")).strip()
    if not source_path and basename:
        source_path = f"{folder.rstrip('/')}/{basename}" if folder else basename
    if not source_path:
        raise ValueError(f"{path}: every version needs project_file_path or project_file_basename")
    source = PurePosixPath(source_path)
    details["project_file_path"] = source_path
    if not details.get("project_file_basename"):
        details["project_file_basename"] = source.name
    if not details.get("project_file_folder"):
        details["project_file_folder"] = "" if str(source.parent) == "." else str(source.parent)
    return details


def _load_project_files(data_directory=PROJECT_DATA_DIRECTORY, **kwargs):
    """Load and validate every user definition in a stable order."""
    project_files = definition_files(data_directory)
    if not project_files and not any((Path(data_directory) / "harvested").glob("*/*.yaml")):
        raise FileNotFoundError(f"No project definitions found in {data_directory}")

    projects = []
    for path in project_files:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        if not isinstance(data, dict):
            raise ValueError(f"{path}: expected a YAML mapping")
        github_user = data.get("github_user")
        if not isinstance(github_user, str) or not github_user.strip():
            raise ValueError(f"{path}: github_user is required")
        entries = data.get("projects")
        if not isinstance(entries, list):
            raise ValueError(f"{path}: projects must be a list")
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError(f"{path}: every projects entry must be a mapping")
            repository = entry.get("github_repository")
            if not isinstance(repository, str) or not repository.strip():
                raise ValueError(f"{path}: github_repository is required for every project")
            versions = entry.get("versions")
            if not isinstance(versions, list) or not versions:
                raise ValueError(f"{path}: {repository} must define at least one version")
            if not all(isinstance(version, dict) for version in versions):
                raise ValueError(f"{path}: {repository} versions must be mappings")
            github_url = entry.get("github_url") or f"https://github.com/{github_user}/{repository}"
            projects.append({
                "github_user": github_user,
                "github_repository": repository,
                "github_url": github_url,
                "repository_url": entry.get("repository_url") or f"{github_url}.git",
                "versions": [_normalise_version(version, path) for version in versions],
            })
    working_harvested_projects(projects=projects, data_directory=data_directory, **kwargs)
    return projects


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


def main(**kwargs):
    options = kwargs.get("options", [])
    data_directory = kwargs.get("data_directory", PROJECT_DATA_DIRECTORY)
    history_file = Path(data_directory) / "historical.yaml"
    from action_generate import project_identifier
    historical = {}
    if history_file.is_file():
        for record in yaml.safe_load(history_file.read_bytes())["records"]:
            identifier = project_identifier(record)
            if not identifier or identifier in historical:
                raise ValueError(f"{history_file}: invalid or duplicate historical ID {identifier}")
            historical[identifier] = record
    for project in _load_project_files(data_directory, historical=historical, board_index=kwargs.get("board_index")):
        for version_details in _collapse_historical_versions(project["versions"]):
            version_details = dict(version_details)
            option = {
                "taxonomy_1": "oomp",
                "taxonomy_2": "project",
                "taxonomy_3": "github",
                "taxonomy_4": _normalize_project_slug(project["github_user"]),
                "taxonomy_5": _normalize_project_slug(project["github_repository"]),
                "project_github_user": _normalize_project_slug(project["github_user"]),
                "project_github_repository": project["github_repository"],
                "project_github_url": project["github_url"],
                "project_git_url": project["repository_url"],
                "project_git_ref": version_details.get("git_ref", "main"),
                "project_sparse_checkout": bool(version_details.get("sparse_checkout", False)),
                "project_version": version_details.get("version", "current"),
                "project_file_folder": version_details.get("project_file_folder", ""),
                "project_file_basename": version_details.get("project_file_basename", ""),
                "project_file_path": version_details.get("project_file_path", ""),
                "project_file_path_original": version_details.get("project_file_path_original", ""),
                "project_file_extensions": list(
                    version_details.get("project_file_extensions", PROJECT_FILE_EXTENSIONS)
                ),
                "project_match_overrides": {},
                "project_match_blocked": dict(version_details.get("match_blocked", {})),
                "project_review_notes": list(version_details.get("review_notes", [])),
                "production_board_source": version_details.get("production_board_source", ""),
                "production_oomp_metadata_board": version_details.get("production_oomp_metadata_board", ""),
                "production_exclude_references": list(version_details.get("production_exclude_references", [])),
                "production_lcsc_overrides": dict(version_details.get("production_lcsc_overrides", {})),
                "production_rotation_offsets": dict(version_details.get("production_rotation_offsets", {})),
                "production_position_offsets_mm": dict(version_details.get("production_position_offsets_mm", {})),
            }
            board = _normalize_project_slug(version_details.get("board", ""))
            if board:
                option["taxonomy_6"] = board
                option["taxonomy_7"] = _normalize_project_slug(version_details.get("version", "current"))
                option["project_board"] = board
                option["project_board_name"] = version_details.get("board_name", board.replace("_", " "))
                option["project_board_url"] = version_details.get("board_url", "")
            else:
                option["taxonomy_6"] = _normalize_project_slug(version_details.get("version", "current"))
            if str(version_details.get("source_format", "kicad")).strip().lower() != "kicad":
                option["project_source_format"] = version_details["source_format"]
            if version_details.get("products"):
                option["project_products"] = version_details["products"]
            options.append(option)
    if historical:
        active_ids = {project_identifier(option) for option in options}
        for identifier, option in historical.items():
            if identifier != project_identifier(option):
                raise ValueError(f"Saved board taxonomy does not match its existing ID {identifier}")
            if identifier not in active_ids:
                options.append(option)


if __name__ == "__main__":
    main()
