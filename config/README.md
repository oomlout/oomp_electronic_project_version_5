# Project definitions

The editable source of the project catalogue: boards, revisions, upstream
locations, and the review decisions that belong to each version.

**[Back to Electronic Projects](../README.md)** · **[Worked example](../ADDING_PROJECTS.md)** · **[Processing tools](../kicad_agents/README.md)**

## Where definitions live

Edit `config/<owner>/<category>.yaml` to add a repository or change its board
revisions. Categories cover displays, sensors, power, audio, communications,
controllers, interfaces and general boards. Keep a repository's versions
together. Populate discovers the files in sorted order. The importer chooses
a category for new repositories from their name.

The three preserved revisions live in `historical.yaml` with their saved build
options. The harvester writes its product shortlist to [boards.yaml](boards.yaml),
including candidates still awaiting a PCB decision.

## Board holders

[holders.yaml](holders.yaml) maps exact project folder names to folder names under
[`parts/` in the OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts).
Before adding a link, check the board revision, PCB dimensions and mounting hole
positions against the holder's `working.yaml`. Confirm that its folder includes
printable files. Run `action_make_readme.bat` to refresh the links. Projects
without a confirmed match link to the catalogue.

## Vendor product records

Verified vendor product records also live in `harvested/<provider>/<product-id>.yaml`.
Each record identifies the product and its board type and includes a `project` mapping
with the GitHub owner, repository and a `version` mapping in the format below.
The normal populate stage reads these records offline. Products pointing at the same
repository, version and CAD path attach to the same board. Existing project definitions
retain their board identifiers and review decisions. The generated board metadata carries
the vendor product links in `project_products`.

Populate also checks preserved board records and the Adafruit/SparkFun PCB inventory.
An inventory-only match retains its raw vendor evidence until a board definition exists.
Duplicate vendor IDs with conflicting board assignments raise an error. Separate vendor
products can share one board, with each storefront URL retained as `project_products[].product_url`.

## Minimal definition

This is a schema example; replace the placeholders with a real board:

```yaml
github_user: example_user
projects:
  - github_repository: example_board
    versions:
      - project_file_path: hardware/example_board
```

## Defaults and optional fields

| Field | Default |
| --- | --- |
| `github_url` | `https://github.com/<github_user>/<github_repository>` |
| `repository_url` | The GitHub URL followed by `.git` |
| `version` | `current` |
| `git_ref` | `main` |
| `project_file_extensions` | `[.kicad_pcb, .kicad_sch, .kicad_pro]` |

Add `board`, `board_name`, `board_url`,
`sparse_checkout`, and the `project_file_*` fields when the repository needs
them. A repository may have multiple version records; `current` is selected in
preference to historical entries, otherwise the newest numeric version is used.
For PCB-only KiCad projects, set `project_file_extensions` on that version to
`[.kicad_pcb]`; the default is `[.kicad_pcb, .kicad_sch, .kicad_pro]`.

## Matching and review decisions

Keep `match_blocked`, `review_notes`, and production metadata alongside the
version that they describe. Do not add reference-level component matches here:
add a reusable, evidence-based rule in `kicad_agents/oomp_matching_agent.py`.

## Paired Eagle sources

Set `source_format: eagle` for paired Eagle `.brd` and `.sch` files with the
same basename. The refresh action retains them as `source_eagle.brd` and
`source_eagle.sch`, then uses `kicad-cli import` to create the matching
`kicad_file.kicad_pcb`, `.kicad_sch`, and `.kicad_pro` files before continuing
through the standard project pipeline. This needs a KiCad CLI version that
provides the top-level `import` command.
