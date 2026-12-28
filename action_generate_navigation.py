"""Generate the taxonomy navigation tree in one dedicated pass."""

import argparse
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader

import working_oomp_metadata

try:
    # libyaml's C loader parses the ~3000 working.yaml files several times
    # faster than the pure-python loader; fall back when unavailable.
    from yaml import CSafeLoader as _FastSafeLoader
except ImportError:  # pragma: no cover
    from yaml import SafeLoader as _FastSafeLoader

REPOSITORY_ROOT = Path(__file__).resolve().parent
NAVIGATION_ROOT = REPOSITORY_ROOT / "navigation"
TEMPLATE_DIR = REPOSITORY_ROOT / "source_file" / "template_jinja" / "navigation"


def _collect_part_rows(parts_directory: Path, filter_text: str = ""):
    parts = []
    for part_directory in sorted(parts_directory.iterdir(), key=lambda path: path.name.lower()):
        if part_directory.name.startswith(("functional_block","board_pattern","component_role","connector_standard","interface","form_factor")) or not part_directory.is_dir():
            continue
        if filter_text and filter_text not in part_directory.name:
            continue
        working_file = part_directory / "working.yaml"
        if not working_file.is_file():
            continue
        working = yaml.load(working_file.read_text(encoding="utf-8"), Loader=_FastSafeLoader) or {}
        if not isinstance(working, dict):
            continue
        if str(working.get("taxonomy_1", "")) == "navigation":
            continue
        taxonomy = []
        for index in range(1, 16):
            value = str(working.get(f"taxonomy_{index}", "")).strip()
            if value:
                taxonomy.append(value)
        if taxonomy == []:
            continue
        parts.append(working)
    return parts


def _render_navigation_page(navigation_data):
    template = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        trim_blocks=True,
        lstrip_blocks=True,
    ).get_template("canonical.md.j2")
    return template.render(p={"navigation": navigation_data})


def generate(filter_text="", *, shared=True):
    parts_directory = REPOSITORY_ROOT / "parts"
    if not parts_directory.exists():
        raise FileNotFoundError(f"Missing parts directory: {parts_directory}")

    source_parts = _collect_part_rows(parts_directory, filter_text=filter_text)
    navigation_parts = working_oomp_metadata.add_navigation_parts(list(source_parts))

    live = set()
    NAVIGATION_ROOT.mkdir(parents=True, exist_ok=True)

    for part in navigation_parts:
        category_path = part.get("navigation", {}).get("category_path", [])
        # Strip only the leading output-root component.  A taxonomy value may
        # itself be named ``navigation``; a global replacement would silently
        # collapse that real category out of the generated path.
        relative_path = Path(
            working_oomp_metadata._navigation_file_path(category_path).removeprefix("navigation/")
        )
        page_path = NAVIGATION_ROOT / relative_path
        page_path.parent.mkdir(parents=True, exist_ok=True)
        live.add(page_path)
        text = _render_navigation_page(part["navigation"])
        if page_path.is_file():
            old=page_path.read_text(encoding="utf-8")
            footer="Generated from the populated OOMP taxonomy by Roboclick and Jinja."
            if footer in old and footer in text:
                text=text.partition(footer)[0]+footer+old.partition(footer)[2]
        if not page_path.is_file() or page_path.read_text(encoding="utf-8") != text:
            page_path.write_text(text, encoding="utf-8")
    if shared and (REPOSITORY_ROOT/'functional_block_parts/index.yaml').is_file():
        from boards.functional_blocks.navigation.working import publish_navigation
        publish_navigation()
    if not filter_text and (REPOSITORY_ROOT/"report/board_atlas/categories.json").is_file():
        from boards.build.navigation.working import reconcile
        reconcile(live)

    return NAVIGATION_ROOT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="", help="Optional part prefix to limit the navigation build")
    arguments = parser.parse_args()
    generate(filter_text=arguments.filter)


if __name__ == "__main__":
    main()
