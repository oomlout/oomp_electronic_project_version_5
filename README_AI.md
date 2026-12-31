# OOMP electronic projects for agents

GitHub Pages serves functional block viewers and usage navigation. Keep `board_explorer.html` and `ibom.html` in `parts/<id>/oomp_normalized/presentation/` and link to each file on GitHub with `kicad_agents.normalized_readme.github_viewer_url`. The [Pages build](tools/package_pages.py) excludes both downloads and reports the publication size before upload.

**Adding boards?** Follow [source intake](boards/ingestion/source_check/README.md). Check the source package, install the definition and record a handoff for the later build. Keep intake and production ledgers separate. The matching, generation and review commands below belong to later phases.

For the audited bulk handoff, preview with `action_process_only.bat --dry-run`. The [two-pass processor](boards/ingestion/processing/README.md) automatically commits and pushes every 100 successful boards per pass unless given `--no-sync`.

Processing workspaces are temporary. The next attempt retires its predecessor under the board lock. A published match keeps reusable evidence in `parts/<id>/data_not_in_git/analysis/` and releases the run folder. Use `matched_analysis` to locate the matching project. Never infer the main attempt from a directory timestamp alone. See [scratch retention](boards/ingestion/processing/README.md#automatic-scratch-cleanup) for verification and recovery.

New matches write [one uncompressed YAML file per component](boards/matching/component_records/README.md). Use `read_component(path)` to resolve inherited definitions. Keep board-level match data for linked CAD and rendering. The processor's `--cleanup-only` option only removes empty staging folders.

Run `action_migrate_components.bat` for the local component migration. Preview with `--dry-run` and stop from a second terminal with `--stop`. The migration has its own checkpoints and never launches the production queue or Git.

Start with [the human overview](README.md), [the board schema](config/part_details/README.md) and [asset coverage](report/board_assets.md). This is an AI-assisted reference collection. Keep original evidence, generated facts, inferred descriptions and human review decisions distinguishable.

## Refresh all board matches

The [matching index](report/matching_coverage.md) ranks every configured project using saved reference counts. The catalogue pass regenerates it during `make_all.bat`. To refresh just this page, run `python -m boards.build.matches.index.working`.

[watch_make_all.bat](watch_make_all.bat) starts matching and documentation with rendering deferred. **Runs started by the watcher commit and push repository changes even if the build reports errors.** The [staged commit action](action_commit_in_stages.ps1) pushes existing commits, rebuilds the staging area and pushes batches of up to 10,000 files to the current branch on origin. This includes unrelated changes outside the generated files. Direct `make_all.bat` runs remain local. Attaching to an existing run keeps its original settings.

Press Ctrl+C or Q, or run `watch_make_all.bat -Stop`. A deliberate stop finishes the current board or shared step and skips sync. During sync, it stops before the next batch. Use `-Once` for a status check without starting a build. See `data_not_in_git/make_all/progress.log` and `commit.log` for the build and Git output.

Run `make.bat all` for the local catalogue. It checks the live electronics index once and processes each configured project through conversion, matching and the reference build. A changed catalogue or matcher invalidates saved matches. An unchanged run can reuse them. Use the default mode for this task. The assets-only mode deliberately reuses previous matches. See the [intake rules and replay](boards/matching/README.md) for evidence levels and tests.

The [shared publication pass](boards/build/catalogue/README.md) follows the individual projects. Use `make.bat all --assets-only` for a full documentation build from saved CAD and matches. Use `make.bat all --catalogue-only` to restart at the shared pass. This includes diagram generation, numbered functional and pattern examples, the four atlas families, Markdown, indices, contact sheets and local checks. Keep the original harvest and its source hashes intact. A change in circuit membership requires reconciliation before building.

## Render changed matches

For image-only work on a second Windows PC, use [action_render_run.bat](action_render_run.bat). [Setup and options](BUILDING.md#fill-missing-studio-renders-on-a-gpu-computer) · [Discovery](boards/build/render_run/working.py) · [Worker](boards/build/render_run/worker.py)

Preview with `.\action_render_run.bat --dry-run`. Run `.\action_render_run.bat --limit 1` to test the GPU, then repeat without a limit. Each launch rescans board IDs and validates studio PNGs independently of local queues. Inspect `queue.json`, `run.log` and per-board `results.jsonl` under the printed `C:\oomp_board_render\run-*` directory. Only `oomp_normalized/presentation/images/pcb_studio.png` returns to each board. Leave all other updates to the normal regeneration.

`make_all.bat` runs matching with Blender deferred. The match publisher saves `render_pending` in each board’s local `data_not_in_git/published_sha256.json` when the PCB or component placements change. With no render checkpoint it compares the previous match decisions, queuing first matches and changed decisions. A new explanation alone does not trigger Blender.

- `action_render_queued.bat --list` shows pending boards and reasons.
- `action_render_queued.bat` handles only that queue. Skips and failures stay pending for retry.
- `action_render.bat` checks queued boards first and then checks the whole catalogue, including missing images, new models and studio settings.

These render actions are local. [Queue implementation](boards/build/render_queue/working.py) · [Render checks](kicad_agents/render_cache.py)

## Rebuild one board

For queue ingestion see [Terra's runbook](boards/ingestion/README.md). The [source worker](boards/ingestion/sources/working.py) consumes completed import packets and preserves the inspected Git commit alongside each source hash.

The [December 2026 ingestion report](report/board_ingestion_2026_12_26.md) lists the 916 additions and links to the original manifests for each schematic exception. Use the [full asset inventory](report/board_assets.md) for collection-wide counts.

For an acquired Eagle pair use `py -3 -m boards.ingestion.eagle.contacts.working <id> <reference> --check-guide` to compare a published pin table with the source PCB and schematic. See [host contacts](boards/ingestion/README.md#raspberry-pi-and-pico-host-contacts) for limitations and examples.

To audit completed ingestion records use `py -3 -m boards.ingestion.status.working --verify-sources --verify-pinouts --json`. The [contact audit](boards/ingestion/audit/pinouts/working.py) compares generated tables with authored connector overrides. Retain the independent review of physical connectors and page previews.

Use `.\.venv\Scripts\python.exe -m boards.ingestion.audit.features.working` to [check current feature rules](boards/ingestion/audit/features/working.py) against saved analyses, published bills of materials, host contacts and SMD copper faces. Append one or more board IDs for a targeted check.

Read the current queue with `py -3 -m boards.ingestion.status.working`. Use the [serial importer](boards/ingestion/intake/working.py) for repository discovery, the [publisher](boards/ingestion/publish/working.py) for verified reference and MCP builds, and the [full build audit](boards/ingestion/audit/working.py) for exported models, assembly files and electrical findings. A successful repository import only establishes that the queue was processed.

From the repository root, use the exact folder name from `config/part_details/`.

```powershell
$id = 'oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current'
.\make.bat $id
.\make.bat $id --assets-only
.\action_generate_board_assets.bat $id --extract-only
```

The first command populates, converts, matches and publishes. The second just redraws changed references from existing results. The third updates the generated CAD block alone. None of these commands publish to Git. For a missing upstream source set add `--fetch` to the first command. Use `--full` for the established normalized production and Blender workflow. Add `--cad-exports` when STEP and KiCad checks are needed. Some older batch launchers include Git checkpoints.

## Functional block research

Use the [MCP circuit walkthrough](mcp_server/AI.md#find-and-compare-circuits) for pattern discovery, board decomposition and comparisons. Start with `search_board_patterns`, then use `get_board_blocks` and `compare_functional_blocks`. The [read-only adapters](boards/functional_blocks/mcp/working.py) consume the published catalogue and example registry. They leave the harvest and CAD untouched.

For interfaces, connector standards, form factors and component roles, join [the atlas index](report/board_atlas/categories.json) by full project ID. Its example paths are relative to parts. Read the [evidence rules and rebuild instructions](boards/board_atlas/README.md) before changing categories. Preserve the stable example numbers. Missing entries indicate insufficient evidence under the current rules.

Use the [example registry guide](boards/functional_blocks/examples/README.md) to resolve an original design ID. A functional part owns its numbered examples and their layouts. Keep the historic source IDs in the harvest evidence.

See the [pattern guide](boards/functional_blocks/PATTERN_GUIDE.md) and [square viewer build instructions](boards/functional_blocks/squares/README.md). The browser reads saved catalogue data. Three examples have proposed rule bindings. Preserve recorded review status and public IDs.

[Numbered board patterns](boards/functional_blocks/pattern_examples/README.md) use a technical family and one permanent example address per source board. See [connector roles and measured pitch](boards/functional_blocks/connectors/README.md) and [circuit evidence](boards/functional_blocks/circuits/README.md) before attributing a header or bypass capacitor to a device.

See the [Wave A report](report/functional_blocks/harvest/wave_a/README.md), [agent instructions](boards/functional_blocks/AGENTS.md) and [build guide](boards/functional_blocks/README.md). Run `python -m boards.functional_blocks.working --check` to verify the ten approved board partitions. Query `search_functional_blocks` for assigned examples. Keep source-only examples separate from completed partitions.

## Module map

For schematic research use the [MCP workflow](mcp_server/AI.md#follow-a-schematic-before-inspecting-copper). Generate saved netlists and sheet PDFs with `action_generate_mcp_schematics.bat <id>`. See [coverage and source limitations](report/mcp_schematics.md). Read schematic pin assignments before using PCB trace lengths.

Keep new capabilities in a named folder with a small `working.py`. Keep entry points thin. Use package imports from the repository root.

| Responsibility | Implementation |
| --- | --- |
| Circuit inspection | [KiCad netlist and sheet parser](boards/cad/schematic/working.py), [MCP cache](mcp_server/schematic/working.py), [schematic and PCB comparison](mcp_server/schematic/compare/working.py) |
| One-board orchestration | [boards/build](boards/build/working.py) |
| Offline KiCad dataset | [Windows build and validation commands](dataset_generator/README.md), [source adapter](boards/dataset/working.py), [generator](dataset_generator/working.py) |
| KiCad fundamentals | [Local commands and test procedure](dataset_generator/fundamentals/README.md), [practice recorder](boards/practice/working.py), [offline generator](dataset_generator/fundamentals/working.py), [curriculum preparation](boards/curriculum/working.py) |
| Combined Hugging Face dataset | [Publication instructions](boards/huggingface/curriculum/README.md), [release audit](boards/huggingface/curriculum/audit.py), [card and examples](boards/huggingface/curriculum/working.py) |
| KiCad with OOMP | [Generation, offline replay and testing](boards/kicad_with_oomp/README.md), [CLI](boards/kicad_with_oomp/working.py), [MCP evidence](dataset_generator/kicad_with_oomp/evidence.py), [geometric preferences](dataset_generator/kicad_with_oomp/layout.py) |
| Taxonomy and portable YAML | [definitions](boards/definitions/working.py), [GitHub fields](boards/definitions/github/working.py), [harvest](boards/definitions/harvest/working.py) |
| Original CAD | [acquisition](boards/definitions/download/working.py), [materialization](boards/definitions/sources/working.py), [legacy migration](boards/definitions/migrate/working.py) |
| Saved records | [population](boards/population/working.py), [inventory](working_oomp_board_index.py) |
| Conversion, matching and rendering | [normalized runner](action_run_normalized_eagle.py), [stage adapter](kicad_agents/project_stages.py), [matcher](kicad_agents/oomp_matching_agent.py) |
| CAD evidence | [extraction](boards/cad/working.py), [outline](boards/cad/outline/working.py), [connectors](boards/cad/connectors/working.py), [YAML update](boards/cad/record/working.py) |
| Sheets and previews | [package](boards/presentation/working.py), [drawing frame](boards/presentation/sheet/working.py), [dimensions](boards/presentation/dimensions/working.py), [pinout](boards/presentation/pinout/working.py), [overview](boards/presentation/reference/working.py) |
| Optional manufacturing references | [KiCad exports](boards/cad/exports/working.py) |
| Publishing | [managed assets](boards/presentation/publication/working.py), [board documentation](boards/documentation/working.py), [verification](boards/verification/working.py) |

## Ownership and evidence

- Keep authored changes above the generated CAD marker in `config/part_details/<id>/working.yaml`. Preserve the ID and previous reviews. The top-level `cad` field is reserved. Use quoted pad numbers in `connector_overrides`.
- Original data belongs in the same definition folder under `original/`. Preserve hierarchical paths. Check hashes and capture the upstream URL and revision. Keep product evidence in `config/harvested/`. The shortlist in `config/boards.yaml` may contain products without CAD.
- Population derives `parts_source/<id>/working.yaml` and `parts/<id>/working.yaml`. Preserve `original/`, use `original_converted/` for the pre-match KiCad design, keep linked CAD and reports under `oomp/`, publish human-facing assets under `presentation/`, and store routing and layer caches under `mcp_assets/`.
- For design research read the [MCP agent guide](mcp_server/AI.md) and [setup instructions](mcp_server/README.md). Start with `catalog_summary` and `search_boards`. Refresh the server index after changing project inputs. Distinguish total routed copper on a net from a path between pads.
- The [component library](BUILDING.md#component-library-setup) is read-only here. Accepted matches link to `https://oom.lt/<oomp_id>`. Keep proposed IDs separate. Review match failures in `oomp/matches.json` and `presentation/unmatched_parts.json`.
- CAD geometry comes from Edge.Cuts. Connector detection is heuristic. Keep native numbering and check views against both faces. Distinguish signal pads from numbered shield tabs. Treat missing net names, ambiguous supply levels and unlabelled pins as unresolved.
- `board_reference.pdf` is one page. `contact_sheet.pdf` contains every drawing and pin table page. PNG and SVG drawings preview page one. CSV files preserve complete values. `survey.png` combines the sheets and an available board view.
- Check `oomp_normalized/generated_reference.json` for file hashes and `generated_exports.json` for the optional KiCad source and version. Temporary builds, local publication ledgers and analysis stay under `data_not_in_git/`. Resolve edits before replacing a managed asset.

## Validation

Run `python -m pytest -q tests/test_modular_boards.py tests/test_project_definitions.py tests/test_harvested_projects.py`. For a batch use `action_generate_board_assets.bat all --jobs 3`, then `python -m boards.verification.working` and `python tools/update_readme_status.py`. Inspect `build/board_assets/verified.json` and the coverage report. Visually inspect a portrait board, a circular outline, a multi-page header and any edited example. An exported check report alone does not establish manufacturability.

## Local functional catalogue

The [dashboard](report/functional_blocks/harvest/catalogue/dashboard.md) tracks the [frozen assignments](report/functional_blocks/harvest/catalogue/queue.csv), independently of the ten baseline projects. The per-ID ledger records the latest acceptance decision. Generated proposals, search results and nearby layouts are evidence for review. They do not imply approval, an ideal or hardware testing.

Run `.venv\Scripts\python.exe -m boards.functional_blocks.catalogue.working --check` before resuming with `--resume`. The lead holds the local generation lock. An unfinished review stops automatic advancement at the wave boundary. Use `--targets SHORT ...` for local repairs. Run the `audit.working`, `verify.working` and `review.working` modules inside `boards.functional_blocks.catalogue` with the wave letter in that order. The review needs the independent electrical and visual receipts. See the [guide](boards/functional_blocks/AGENTS.md) for evidence requirements and the [wave reviews](report/functional_blocks/harvest/catalogue/reviews) for corrections.

For Wave G onward, run `python -m boards.functional_blocks.catalogue.headers.index.working G` with the current wave before review. Without a wave it checks all generated boards. Browse [headers by function](navigation/functional_block/connector/header/BY_FUNCTION.md) or call `search_functional_blocks(board="abac98", header_type="spi")`. A single header can expose several buses. Check `header_evidence` for the net, peer references and pins and `catalogue_status` for incomplete evidence.

### Frozen catalogue verification

Start with [the review and restart notes](report/functional_blocks/harvest/catalogue/README.md#restart-and-correction-checks). For an inspection use the full project ID and `search_functional_blocks`. Check `board_review` even on a zero-hit result. An isolated sheet or an unassigned pad cannot establish an external connection. For a split component use the numeric sheet and unit from its schematic placements. The MCP layer supplements verified cross-sheet locations and returns shield warnings without changing the XML cache.

Use `python -m boards.functional_blocks.catalogue.headers.verify.working` to verify functions and pin links. After all wave receipts are present, run `python -m boards.functional_blocks.catalogue.reconcile.working` and then `python -m boards.functional_blocks.catalogue.restart.working --closed`. The first command rebuilds the local inventory and decision reports. The second compares hashes and timestamps across an actual resume. Keep the working tree quiet during these checks. An error requires inspecting the identified file or board before targeting a rebuild.

