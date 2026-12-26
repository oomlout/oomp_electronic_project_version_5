# Adding projects

[Set up the tools](BUILDING.md) · [Board folder guide](config/part_details/README.md) · [Import a GitHub repository](kicad_agents/PROJECT_IMPORT_AGENT.md)

## 1. Define the board

Use the importer for a queued repository. It writes each selected design to its own `config/part_details/<id>/working.yaml`. For a manual entry, use the [Easyduino Uno definition](config/part_details/oomp_project_github_hanqaqa_easyduino_atmega328p_arduino_uno_current/working.yaml) as the pattern. Start with only the authored portion above the generated marker.

- Set the taxonomy in order. Start with `oomp`, `project`, `github`, owner and repository. Add the board slug when needed, then the revision. Join the non-empty levels with underscores for the folder name.
- Set `project_github_user`, `project_github_repository`, `project_github_url`, `project_git_url`, `project_git_ref` and `project_version`. Keep repository and file spelling exact. Use `current` for the moving revision. Give older releases their own folders.
- Set the board name, URL and `project_file_path` without an extension. Keep `project_file_folder` and `project_file_basename` consistent. For Eagle set `project_source_format: eagle`. For KiCad declare the actual `project_file_extensions`.
- Clear inherited source files, product links, holder links, reviews and production overrides. A new board can start with `source: {files: []}`.

## 2. Supply the inputs

Run `make.bat <id> --fetch` to acquire the declared GitHub design once. This uses the configured ref and relative path. It retains downloaded source hashes and follows local schematic sheet references.

For offline work place `working.brd` and `working.sch`, or `working.kicad_pcb` plus available KiCad companions, under the definition's `original/`. Include local sheets and libraries in their relative folders. List every input relative to `original/` in `source.files` and run `make.bat <id>`. Keep the manufacturer's original licence with the design.

## 3. Check the publication

Open `parts/<id>/README.md`. Confirm the outline size and hole centres against the source. Check connector pad order, face and labels against the schematic. Apply [reviewed corrections](config/part_details/README.md#review-a-connector) above the marker. Investigate unmatched components in `oomp_normalized/presentation/unmatched_parts.json`. Record exclusions in `project_match_blocked` with reasons and use `project_review_notes` for context.

Use `make.bat <id> --full` for the complete KiCad, interactive and Blender pipeline. Use `--assets-only --cad-exports` to add STEP, KiCad checks and schematic views to a saved conversion. Review [fabrication outputs](kicad_agents/PRODUCTION_JLC_GUIDE.md) independently before ordering. These local commands leave Git publishing to you.

