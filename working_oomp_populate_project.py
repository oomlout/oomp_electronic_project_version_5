"""Populate project parts from user-owned YAML definitions.

Each board owns config/part_details/<id>/working.yaml and its source assets.
"""

from pathlib import Path

import yaml
from board_catalog import CONFIG_DIR, definition_files, read_group
from boards.definitions.github.working import definition, _normalise_version
from boards.definitions.harvest.working import (
    working_harvested_projects, working_attach_product, _select_active_version, _collapse_historical_versions,
)

PROJECT_DATA_DIRECTORY = CONFIG_DIR


def _load_project_files(data_directory=PROJECT_DATA_DIRECTORY, **kwargs):
    """Load and validate every user definition in a stable order."""
    project_files = definition_files(data_directory)
    if not project_files and not any((Path(data_directory) / "harvested").glob("*/*.yaml")):
        raise FileNotFoundError(f"No project definitions found in {data_directory}")

    projects = []
    for path in project_files:
        data = read_group(path)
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
            if "_definition" in version_details:
                saved = version_details["_definition"]
                if version_details.get("products"):
                    saved["project_products"] = version_details["products"]
                options.append(saved)
                continue
            option = definition(project, version_details)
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
