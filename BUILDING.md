# Building OOMP electronic projects

[Back to the catalogue](README.md)

## Set up a local checkout

Use **Python 3.12 or later**. On Windows, the clone command below enables long paths.

```powershell
git clone -c core.longpaths=true https://github.com/oomlout/oomp_electronic_project_version_5.git C:\gh\oomp_electronic_project_version_5
cd C:\gh\oomp_electronic_project_version_5
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\Activate.ps1
python action_doctor.py
```

Choose another destination if needed. For an existing checkout, run
`git config core.longpaths true` once. The doctor command reports prerequisites
without changing the checkout.

| Tool | Used for |
| --- | --- |
| KiCad CLI and libraries | Conversion and production output |
| KiCad's Python with `pcbnew` | InteractiveHtmlBom |
| Inkscape | PNG rendering |
| Blender | Studio renders of OOMP-matched assemblies |
| Git | Explicit upstream-source refreshes |

KiCad 10 supports Eagle PCB import, but its CLI does not import an Eagle
schematic/project pair. The existing paired-source refresh path requires a CLI
providing `kicad-cli import`. Use KiCad's
**File → Import Non-KiCad Project** for paired Eagle conversion, then save native
inputs. The migrated native KiCad inputs build without refreshing Eagle sources.

InteractiveHtmlBom uses Python with KiCad’s `pcbnew` bindings. Set
`KICAD_PYTHON` to that interpreter when it is installed separately. For newer
PCB formats the BOM stage asks KiCad to export a compatible temporary copy.

The matcher, drawings and Blender read the same OOMP Electronics checkout.
The project uses the local checkout when present. On first use without one,
it clones the library into the ignored `component_catalog/` directory.
See [component library setup](#component-library-setup) for paths and updates.

## Build a selected project

For a migrated board with an `oomp_normalized/original/source_manifest.yaml`,
run `action_main.bat [action] [all|board-folder]` from Windows. With no
arguments it runs the full workflow on every migrated board with saved
sources, in folder-name order. Each board finishes before the next starts.
Pass a folder name from `parts/` to select a single board.
`action_main.bat --help` prints the parameters. Each run streams timestamped
progress to the terminal and saves a log under `parts/<board-folder>/log/`.
Convert-only runs each board in the same queue process and streams KiCad's
output to that terminal as it arrives.

The full, setup, convert, match and README batch launchers share a Git checkpoint counter across runs. Each
successful board action saves a local snapshot of that board’s `parts/`
folder. Repeating an action on a pending board updates its snapshot and
counts once. At 100 distinct boards, the launcher commits the changed board
files on `main` and pushes to `origin/main`. Smaller groups carry over to the
next run. Git-ignored logs and scratch files stay local. The multi-board
generator counts a rebuilt workbook when its final manifest succeeds.

Render and clear-match runs skip Git checkpoints. Run the launchers from the main checkout. If a push fails, the launcher
reports the error and retains the checkpoint. The next run retries it before
processing another board.

| Action | Shortcut | Inputs and results |
| --- | --- | --- |
| `full` | `action_main.bat` | Runs conversion, extraction, matching, documentation, interactive BOM, fabrication, renders and the board README. |
| `setup` | `action_setup_no_render.bat` | Builds the board and saves the Blender scene for later rendering. |
| `convert` | `action_convert_only.bat` | Verifies the source manifest and publishes imported Eagle or native KiCad files under `original_converted/`. |
| `match` | `action_match_only.bat`, `action_generate_no_render.bat` | Reads converted KiCad sources and refreshes match results. Reuses boards whose inputs and saved results are current. |
| `clear-match` | `action_clear_match_only.bat` | Clears the three published match reports (matches, part counts and unmatched parts). Defaults to all boards, or accepts one board folder. Run `action_match_only.bat` afterwards to extract and match again. |
| `render` | `action_render.bat` | Checks each saved render, publishes missing or changed `presentation/images/pcb_studio.png` files and refreshes the board README when needed. |
| `readme` | `action_make_readme.bat` | Rebuilds the board-root README from published matches and available presentation and fabrication outputs. |

Each stage shortcut runs a pass over all boards by default. Convert-only checks
the current source hashes against the last conversion and checks that the
expected outputs exist. It logs “source unchanged” and moves on. A pending Git
checkpoint retries publication separately. The
queue reports missing prerequisites and continues after individual build failures. The
final summary lists the totals and failed board names. A Git checkpoint error
stops the queue so the pending publication can be retried. The board-named
Adafruit and SparkFun batch files also default to the full queue.

Each shortcut accepts the optional board folder as its first argument. On a
fresh board, run `convert` before `match`. After `match`, run `render` to generate
the studio image and update the README, or `readme` to refresh it from existing
files. If the local match analysis was removed from `data_not_in_git/`,
run `match` to recreate it for rendering.

### Fill missing studio renders on a GPU computer

Run [action_render_run.bat](action_render_run.bat) on the Windows computer with
the GPU. Use the project checkout that should receive the PNGs. The launcher
does no Git operations or synchronization between computers.

Install Python 3.12 or later with Pillow and PyYAML (`py -3 -m pip install Pillow PyYAML`),
KiCad CLI with 3D models, and Blender with Cycles. Provide a read-only
`oomp_electronic_version_5` checkout beside this project or use an existing
`component_catalog` checkout. The worker never installs or updates that library.
Use `BLENDER_CLI`, `KICAD_CLI` and `OOMP_KICAD_3DMODEL_DIR` for nonstandard locations.

```powershell
.\action_render_run.bat --dry-run
.\action_render_run.bat --limit 1
.\action_render_run.bat
```

Each launch scans `config/part_details` and `parts` by exact board folder ID.
Missing or unreadable studio PNGs need a render. The saved
`oomp_normalized/oomp/matches.json` must match the SHA-256 of
`oomp_normalized/original_converted/working.kicad_pcb`. No local workbook,
prepared scene or queue entry is required. A readable PNG is preserved even
if matches have changed. To replace one, use `--board <full-board-id> --force`.
Using `--force` alone selects every eligible board.

The preview checks files and tool locations without launching the worker.
A normal run with work available starts the generated `worker.bat` automatically
and waits for it. Cycles selects a supported GPU and logs its name. To select a
backend use `--device OPTIX`, `CUDA`, `HIP` or `ONEAPI`. Use `--device CPU` for an
explicit CPU run. The default stops if Blender cannot find a supported GPU.

Each run has a new `C:\oomp_board_render\run-*` directory. See `queue.json` for the
selected IDs, input hashes and blocked boards, `run.log` for progress and errors,
and `results.jsonl` for each attempted board's outcome, timing, device, model
counts and successful image hash. Work files are temporary. Rerun the launcher
after interruptions or failures to discover remaining and newly added boards.
The exit code is nonzero for blocked boards, failed renders or setup errors.

The worker checks the new PNG and its dimensions, then rechecks the PCB, matches
and destination before publishing only
`parts/<id>/oomp_normalized/presentation/images/pcb_studio.png`.
Documentation, coverage, render checkpoints and local queue records stay untouched.
The usual build handles those separately.

### What triggers a render

`action_render.bat` checks the converted PCB, component placements, model files
and studio settings against `data_not_in_git/render_state.json` for each board.
The first pass checks existing scenes against their coverage, input timestamps
and published checksums. Later passes use content hashes. The log distinguishes
current images from boards that still need conversion or matching.

Changes to the converted board, accepted placements or their 3D models rebuild
the assembly. If the PCB has changed since matching, run matching first.
Lighting and camera changes can reuse a cached assembly. An edited
`studio.blend` or a missing PNG only needs the image rendered again.
Changes to README links or match explanations can refresh the board page
without launching Blender. A failed render is retried on the next pass.

### Extract and match without rendering

Run `action_generate_no_render.bat` to match all boards with converted KiCad
sources. Pass a board folder or use `--filter` to match part of a folder name.

```powershell
.\action_generate_no_render.bat --work-minutes 20 --seed 42
.\action_generate_no_render.bat --filter adafruit_rgb_lcd_shield
```

The queue visits boards in folder-name order by default. `--seed` shuffles the
order reproducibly. `--work-minutes` limits when new boards can start and the
current board finishes. Use `--force` to rebuild current match results.

Matching reads `oomp_normalized/original_converted/working.kicad_pcb` and the
saved schematic when available. It updates `oomp_normalized/oomp/matches.json`
and the `part_counts.json` and `unmatched_parts.json` files under
`oomp_normalized/presentation/`. Full analysis stays in `data_not_in_git/`.

The latest matching pass writes `build/normalized_match/build_result.json` with
completed, reused, skipped, failed and pending boards. Its
`quick_wins.json` ranks review items from the completed and reused boards in
that pass. The legacy generator writes its own reports under `report/`.

The batch launcher uses the Git checkpoints described above. Pass
`--no-github-checkpoints` to run matching locally without Git publication.

### Refresh the repository overview

Run `python tools/update_readme_status.py` from the repository root to recount
the files in `parts/` and update just the dated section of the [main README](README.md).
Use a full checkout. A partial checkout gives partial counts.

The gallery combines eight cached `data_not_in_git/studio.blend` scenes at the
same physical scale. Run `action_render.bat` for each board in
[the gallery script](tools/render_project_gallery.py) to prepare missing scenes.
With Blender on your path, run these commands from the repository root.

```powershell
blender -b --python-exit-code 1 -P tools/render_project_gallery.py -- --preview
blender -b --python-exit-code 1 -P tools/render_project_gallery.py
```

The preview goes to `build/gallery-preview.png`. The full render updates
`docs/project-gallery.png`. The gallery changes the solder mask and pad colours
in memory and leaves the saved board scenes intact.

## Generate board documentation

Run `action_generate.bat` to extract, match and document the collection.
For migrated boards the generator reads `oomp_normalized/original_converted/`
and keeps its working files under `data_not_in_git/run-generate/`. It publishes
the explorer and drawings under `oomp_normalized/presentation/`, refreshes
the match reports and writes the board README. A documentation pass preserves
existing renders, interactive BOMs and fabrication outputs. The generator also
supports older workbooks with `data/kicad_file.kicad_pcb`.

The first pass builds local checkpoints. Subsequent runs reuse completed
stages when their inputs and outputs are current. The batch launcher enables
Git checkpoints by default. To run a single project locally, use
`action_generate.bat --filter <project-id> --no-github-checkpoints`.

`report/build_result.json` lists skipped boards and the missing prerequisites.
For a missing conversion, run `action_convert_only.bat <project-id>` first.
For a missing source or hierarchical sheet, restore the source files and
update the source manifest before conversion. A PCB without a root schematic
can still build from its footprints.

Use the project folder name as the ID.

```powershell
$projectId = 'oomp_project_github_hanqaqa_easyduino_esp32_current'
python action_generate.py --filter $projectId
```

To explicitly fetch upstream changes and run the production, image, and
interactive BOM stages, run the following command.

```powershell
python action_generate.py --filter $projectId --refresh-sources --production --images --ibom
```

Normal generation uses saved project inputs. Source refresh is explicit, so a
documentation rebuild cannot silently fetch a different upstream board.
`--regenerate-pngs` replaces preserved PNGs. Missing tools, missing inputs and
failed stages must be resolved before claiming a complete build.

| Task | Command |
| --- | --- |
| Populate definitions without building projects | `python action_generate.py --populate-only` |
| Refresh the component-usage pages | `python action_generate_usage.py` |
| Run the project test suite | `python -m pytest` |
| Check independence from sibling repositories | `python -S tools/run_isolated_tests.py -q` |

### Work on the collection in batches

Each board folder is a workbook. Its source, per-reference text records, review
notes, generated drawings and production files stay together. The queue can stop
between jobs and resume from local checkpoints under `build/workbooks/`.

```powershell
# Give all ready matching and asset stages a 20-minute window to start jobs.
.\action_generate.bat --work-minutes 20 --seed 42

# Check saved progress from a second terminal while the queue runs.
.\action_generate.bat --status

# Refresh the AI review report, including after stopping a run.
.\action_generate.bat --review-log

# Build or refresh only the Blender pipeline for one board.
.\action_generate.bat --filter hanqaqa_easyduino_esp32_current --stage blender

# Select several outputs, including their prerequisites.
.\action_generate.bat --filter hanqaqa_easyduino_esp32_current --stage docs --stage production
```

The queue picks one board at a time and runs its selected stages in dependency order
before starting the next board. The weighted board order favours new work, edited
boards and work that has waited longer. A failed stage blocks its dependent stages.
A running job finishes before the worker stops. The default unbudgeted command
builds documentation. `--blender` adds a studio render to that build.
`--force` reruns the selected graph. Upstream refresh still requires
`--refresh-sources`. One worker owns a checkout at a time.

`report/build_result.json` records the seed, job order, reasons, failures and
remaining work. Save a copy and pass it to `--replay <report.json>` to visit
those jobs in that order. Matching decisions still come from the existing rules
and reviewed overrides. `report/matching_research.json` groups outstanding
identities across visited boards and links them to their references. The
existing one-repository intake and ambiguity-review procedure is described in
the [project import guide](kicad_agents/PROJECT_IMPORT_AGENT.md).

Give a reviewing agent `report/quick_wins.json`. It ranks outstanding groups by
affected references (including schematic-only records), boards and available identity evidence. Each reference
includes its workbook, source file and reasons. Match records include the
manufacturer part number when available and the catalogue candidates with their
scores. The report also covers missing models, placement problems and suspected
artwork exclusions. Explicitly blocked matches and stage failures have separate
lists. Each completed match or assembly stage contributes its latest saved
result. Running `--review-log` refreshes the report without starting a worker.

During a build, `report/review_events.jsonl` records completed and failed jobs.
Each new or reused match writes a JSON line with the project, source path,
checkpoint time, logging time and match summary. The percentage counts matched
references out of all references eligible for matching. Artwork and other
inapplicable records appear in the excluded count. The terminal lists each
unmatched, ambiguous or blocked reference under the summary with its reason.
Match and assembly events contain the board's complete review list for that
stage, including an empty list when every issue clears. Retries add history.
The ranked report counts each current issue once.

### Legacy workbook renders

Run `--stage blender` with KiCad 10.99, Blender and the electronics checkout.
The default model source is the `parts` directory of the electronics repository
configured in `project_config.json`. Pass `--model-parts <directory>` for a
different checkout. `BLENDER_CLI` and `KICAD_CLI` can override executable discovery.

The renderer strips upstream component models from a temporary PCB. Each
populated placement needs an accepted OOMP match and an OOMP model registered
against numbered pad centres. It supports OOMP’s centred straight-header STEP
geometry and STEP references in OOMP machine- or hand-solder footprints. A
matching display recipe checksum is verified when supplied. Model placement
uses the PCB side, origin and rotation, including the KiCad 10.99 transform
form. Do-not-populate references and physical holes remain visible on the
board as appropriate.

Each workbook saves `images/pcb_studio.png` and `data/blender/coverage.json`.
The coverage report lists missing models, unresolved placements, exclusions
and the source hashes for placed models. The intermediate GLB stays in the
local build cache. Edit [the studio preset](styles/blender_studio.json) to
adjust the softboxes, solder-mask reflections, component finishes, camera or sample count.
Editing the preset reruns just the studio render.

For a model whose coordinate frame has been reviewed, a workbook can store
`data/blender/model_bindings.json` keyed by accepted OOMP ID. Each entry has
a `path` relative to the electronics checkout, a pinned `sha256`, and optional
KiCad model `offset` (mm), `rotate` (degrees) and `scale` triples in the OOMP
footprint frame. It still must pass pad registration.

### Add a board

Edit `config/part_details/<id>/working.yaml` using the
[worked example](ADDING_PROJECTS.md) and [definition guide](config/README.md).
Project IDs and existing
`parts/<project-id>` paths remain stable. Project records under `parts_source`
are derived from these definitions.
Historical records have their own folders, saved Git references and review decisions.

### Watched build with Git sync

[watch_make_all.bat](watch_make_all.bat) starts the deferred-render run and then calls [action_commit_in_stages.ps1](action_commit_in_stages.ps1), even on build errors. This pushes existing commits and all eligible working tree changes to the current branch on origin. The script resets the staging area and commits up to 10,000 files per batch. Ctrl+C or Q stops after the active board or catalogue step and skips sync. During sync a stop takes effect between batches. A second watcher attaches without scheduling another sync.

### Local board builds

Install the packages in `requirements.txt`. The following actions do not checkpoint or push.

| Command | Work performed |
| --- | --- |
| `make.bat <id>` | Populate one project from its definition, convert, match and refresh the board README and printable assets |
| `make.bat all` | Run the local project build for every definition, then rebuild the shared catalogue and verify it |
| `make_all.bat` | Run `make.bat all --skip-render`. Refresh matches and documentation while retaining existing Blender renders and KiCad exports. Rerun the same batch to resume. |
| `make.bat all --assets-only` | Regenerate the presentation, diagrams, illustrated part families and documentation from saved boards and matches |
| `make.bat all --catalogue-only` | Resume the shared diagrams, pages, contact sheets, navigation and validation after the individual projects are ready |
| `make.bat <id> --fetch` | First recover the configured GitHub files if the original set is missing |
| `make.bat <id> --full` | Run the complete normalized workflow including Blender and KiCad exports |
| `make.bat <id> --assets-only --cad-exports` | Add KiCad STEP, DRC, ERC, missing render views and schematic previews to saved outputs |
| `action_generate_board_assets.bat all --extract-only` | Update only the generated CAD block in every board definition |
| `action_generate_board_assets.bat all --jobs 3` | Build reference sheets from saved CAD and matches, skipping unchanged packages |
| `action_generate_board_assets.bat all --cad-exports --jobs 1` | Include the much slower KiCad checks, STEP models and schematic views for the whole collection |
| `python -m boards.verification.working` | Verify source and publication hashes, PDF page counts and coverage |

The asset action also accepts an exact ID in place of `all`. Use `--force` to rebuild a reference package.
The Python equivalents are `python -m boards.build.working` and `python action_board_assets.py`.
KiCad exports use the OOMP design when available, otherwise the converted or native design.
Inkscape adds PNG previews to the SVG schematic pages. STEP geometry depends on the available models.
DRC and ERC reports can contain violations even when the export completes.

## Component library setup

To prepare the library ahead of a build or check the selected path, run

```powershell
.\action_sync_component_catalog.bat
```

1. The project looks for `../oomp_electronic_version_5/parts`. Change
   `component_sync_source` in [project_config.json](project_config.json) to point
   at another electronics checkout root. Local edits are visible to the project.
2. If the configured checkout is unavailable, the project reuses
   `component_catalog/` or shallow-clones the full working tree from
   `component_repository_url` there. First use in this case requires Git and network access.
   Move an unrelated or incomplete directory aside if it blocks the clone.
   If another Git client is still cloning the configured checkout, let it finish
   before running a board job.
3. Both checkouts are read-only after setup. Update the selected electronics repository
   yourself between runs. There is no automatic pull, reset or switch of branches.
   Keep the checkout stable during a batch. The next matching run checks the
   component metadata and rebuilds changed entries automatically.

The matching index and hashes live in `build/component_catalog/matching_index.json`.
The index is disposable. Changed metadata can invalidate previous matches.
Full and setup queues compile it once and verify its fingerprint per board.
Per-board KiCad library generation works on private copies. For a manual check
without a batch file, run `python action_sync_component_catalog.py`.

## Links and publishing

Public repository and Pages addresses are configured in `project_config.json`.
Projects link to canonical component pages. `usage/index.html#<oomp-id>` shows
confirmed project usage and reports incomplete extraction coverage. It also
handles unknown component IDs without requiring a per-component page.

The Pages workflow publishes self-contained board explorers, interactive BOMs and usage pages.
CAD sources, drawings, manufacturing outputs and other downloads are linked from
GitHub. `tools/package_pages.py` checks the publication size before deployment.
Repository settings must use GitHub Actions as the Pages publishing source.

## IC naming

IC component IDs in the electronics catalogue use
`electronic_ic_<function>_<subtype>_<package>_<manufacturer>_<mpn>`.
Function, subtype, and package occupy taxonomy levels **3, 4, and 5**; levels
6–13 are empty and manufacturer/MPN remain at **14/15**. The package is the last
regular taxonomy field. Local `component_taxonomy.package_token` keeps matching
and display code independent of the electronics checkout.

See the [electronics intake guide](https://github.com/oomlout/oomp_electronic_version_5/blob/main/kicad_agents/JLC_PART_INTAKE_AGENT.md)
for adding components under this convention.

## Maintainer reference

[Project tooling](kicad_agents/README.md) · [Adding projects](ADDING_PROJECTS.md) · [Project definitions](config/README.md)

<details>
<summary>Repository split and migration history</summary>

### Repository split — 14 November 2026

The split preserved 915 saved projects and imported a dependency snapshot of
2,966 components. Existing drawings, explorers, manufacturing files and review
decisions were moved without bulk documentation or board regeneration.
Saved reverse usage was relocated without recomputing matches. Twelve projects
were marked as lacking extracted data.

At the split, the isolated project suite passed 92 tests, including native KiCad
conversion and fabrication checks. Four pre-existing assertions concerned the historical
Bus Pirate J302 rotation, IC1 being unmatched despite its saved confirmed match,
an old render zoom, and an old Bus Pirate version expectation. These failures
were checked against the original code/data and retained for separate repair.
The migration does not change board geometry to satisfy them.

### IC naming — 15 November 2026

The catalogue migration moved IC packages after their functional taxonomy and
recomputed MD5/base36/BIP39 codes from canonical IDs. The snapshot manifest
retains its original provenance and records the migration.

</details>
