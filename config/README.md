# Project definitions

[Board folders](part_details/README.md) · [Add a project](../ADDING_PROJECTS.md) · [Build instructions](../BUILDING.md) · [AI guide](../README_AI.md)

Edit `config/part_details/<id>/working.yaml`. Each folder contains one board revision and its original source assets. The GitHub repository, board and version remain searchable fields. Historical revisions keep their existing IDs and source refs. See the [field guide](part_details/README.md) for the generated CAD section and reviewed pin overrides.

## Board holders

Use `holder_id` in the board's own file for a verified [OOBB holder](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts). Check the revision, dimensions, drill centres and printable files. [holders.yaml](holders.yaml) is retained for legacy records. Rebuild the board README to update the link.

## Vendor product records

[boards.yaml](boards.yaml) is the harvest shortlist. Records under `harvested/<provider>/<product-id>.yaml` retain raw vendor evidence. A product can be pending or point at an existing board. Population associates records by source identity and stores the product links in `project_products`. Conflicting vendor IDs are rejected.

Keep board-specific exclusions in `project_match_blocked`, notes in `project_review_notes` and production adjustments in the same definition. Shared component rules live in [the matcher](../kicad_agents/oomp_matching_agent.py).
