"""Normalize a GitHub design into the project_base board schema."""
from pathlib import PurePosixPath
import re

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


def definition(project, version_details):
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
        **({"legacy_match_overrides": version_details["project_match_overrides"]}
           if version_details.get("project_match_overrides") else {}),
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
    if version_details.get("project_schematic_path"):
        option["project_schematic_path"] = version_details["project_schematic_path"]
    if version_details.get("project_eagle_via_array"):
        option["project_eagle_via_array"] = version_details["project_eagle_via_array"]
    if version_details.get("project_source_paths"):
        option["project_source_paths"] = version_details["project_source_paths"]
    if version_details.get("project_legacy_kicad_sources"):
        option["project_legacy_kicad_sources"] = version_details["project_legacy_kicad_sources"]
    if version_details.get("products"):
        option["project_products"] = version_details["products"]
    return option
