# OOMP Electronic Projects

**Explore a board, understand its components, and follow it through to manufacturing files.**

This repository brings electronic board projects into a consistent, browsable
collection. Each project keeps its source files, component records, drawings,
and review results together, with interactive explorers and production outputs
where available. Matched parts link back to the
[OOMP Electronics catalogue](https://github.com/oomlout/oomp_electronic_version_5).

**[Browse projects](navigation/README.md)** · **[Board explorer guide](kicad_agents/BOARD_EXPLORER_GUIDE.md)** · **[Add a project](ADDING_PROJECTS.md)** · **[Component catalogue](https://github.com/oomlout/oomp_electronic_version_5)**

[![Component-placement drawing of the Adafruit PWM Servo Shield][board-image]][example]

*Example: [Adafruit PWM Servo Shield][example]. Browse its saved project record
or [open the interactive board explorer][explorer].*

## Find what you need

| I want to… | Start here |
| --- | --- |
| Browse boards and saved versions | [Project catalogue](navigation/README.md) |
| Inspect components, pins, and routed nets | [Board explorer guide](kicad_agents/BOARD_EXPLORER_GUIDE.md) |
| Add another board | [Adding projects](ADDING_PROJECTS.md) and [definition format](config/README.md) |
| Understand the converted KiCad design | [Conversion and library guide](kicad_agents/KICAD_LIBRARY_GUIDE.md) |
| Review fabrication and assembly outputs | [Production guide](kicad_agents/PRODUCTION_JLC_GUIDE.md) |
| See where an OOMP component is used | [Component usage](https://oomlout.github.io/oomp_electronic_project_version_5/usage/index.html) |

## What a project contains

- **Saved source files and provenance**, including the upstream board and Git reference.
- **Component matching** against a local OOMP catalogue, with unresolved matches
  and review decisions kept visible.
- **Board drawings and interactive explorers**, plus InteractiveHtmlBom where generated.
- **A separate OOMP KiCad design**, conversion reports, and project-local libraries.
- **Manufacturing outputs where generated**, including Gerbers, assembly files,
  and validation reports for review.

Each project lives in `parts/<project-id>/`. Its page links to the available
files and reports. Custom or modified board items are preserved when they cannot
be replaced with verified library assets.

## Set up a local checkout

Use **Python 3.12 or later**. On Windows, enable Git's long-path support when cloning:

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
providing `kicad-cli import`; otherwise it fails explicitly. Use KiCad's
**File → Import Non-KiCad Project** for paired Eagle conversion, then save native
inputs. The migrated native KiCad inputs build without refreshing Eagle sources.

InteractiveHtmlBom uses Python with KiCad’s `pcbnew` bindings. Set
`KICAD_PYTHON` to that interpreter when it is installed separately. For newer
PCB formats the BOM stage asks KiCad to export a compatible temporary copy.

The committed component snapshot supplies matching metadata and existing artwork.
New catalogue syncs copy text records and KiCad text library definitions. They
save checksums for shared artwork. When the electronics checkout is available,
drawings read those verified SVGs in place. An offline build can draw the actual PCB pads.
Set `OOMP_ARTWORK_PARTS` when the shared parts folder is in another location.
Its compiled matching index contains the same IDs and explicit generic rules as
the saved component records, avoiding thousands of metadata reads per board.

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

The board batch launchers share a Git checkpoint counter across runs. Each
successful board action saves a local snapshot of that board’s `parts/`
folder. Repeating an action on a pending board updates its snapshot and
counts once. At 100 distinct boards, the launcher commits the changed board
files on `main` and pushes to `origin/main`. Smaller groups carry over to the
next run. Git-ignored logs and scratch files stay local. The multi-board
generator counts a rebuilt workbook when its final manifest succeeds.

Run the launchers from the main checkout. If a push fails, the launcher
reports the error and retains the checkpoint. The next run retries it before
processing another board.

| Action | Shortcut | Inputs and results |
| --- | --- | --- |
| `full` | `action_main.bat` | Runs conversion, extraction, matching, documentation, interactive BOM, fabrication, renders and the board README. |
| `convert` | `action_convert_only.bat` | Verifies the source manifest and publishes imported Eagle or native KiCad files under `original_converted/`. |
| `match` | `action_match_only.bat`, `action_generate_no_render.bat` | Reads converted KiCad sources and refreshes match results. Reuses boards whose inputs and saved results are current. |
| `clear-match` | `action_clear_match_only.bat` | Clears the three published match reports (matches, part counts and unmatched parts). Defaults to all boards, or accepts one board folder. Run `action_match_only.bat` afterwards to extract and match again. |
| `render` | `action_render.bat` | Publishes `presentation/images/pcb_studio.png`, then refreshes the board README. If the scene is missing, it builds the assembly from the converted PCB and saved match analysis, saves placement coverage and caches `data_not_in_git/studio.blend`. Missing inputs are logged as skips. |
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

### Legacy workbook commands

Copy its ID from a project page. For example:

```powershell
$projectId = 'oomp_project_github_hanqaqa_easyduino_esp32_current'
python action_generate.py --filter $projectId
```

To explicitly fetch upstream changes and run the production, image, and
interactive BOM stages:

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

### Blender studio renders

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

| Example render | Placed OOMP models | Placement report |
| --- | ---: | --- |
| [Easyduino ESP32](parts/oomp_project_github_hanqaqa_easyduino_esp32_current/images/pcb_studio.png) | 27 | [Coverage](parts/oomp_project_github_hanqaqa_easyduino_esp32_current/data/blender/coverage.json) |
| [Bus Pirate 5](parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/images/pcb_studio.png) | 168 | [Coverage](parts/oomp_project_github_dangerousprototypes_buspirate5_hardware_current/data/blender/coverage.json) |
| [Adafruit joystick breakout](parts/oomp_project_github_adafruit_2_axis_joystick_breakout_board_with_mounting_holes_2_axis_joystick_current/images/pcb_studio.png) | 1 | [Coverage](parts/oomp_project_github_adafruit_2_axis_joystick_breakout_board_with_mounting_holes_2_axis_joystick_current/data/blender/coverage.json) |

For a model whose coordinate frame has been reviewed, a workbook can store
`data/blender/model_bindings.json` keyed by accepted OOMP ID. Each entry has
a `path` relative to the electronics checkout, a pinned `sha256`, and optional
KiCad model `offset` (mm), `rotate` (degrees) and `scale` triples in the OOMP
footprint frame. It still must pass pad registration.

### Add a board

Edit `config/<owner>/<category>.yaml`; follow the
[worked example](ADDING_PROJECTS.md) and [definition guide](config/README.md).
Project IDs and existing
`parts/<project-id>` paths remain stable. Project records under `parts_source`
are derived from these definitions.
Historical records no longer present in the active definitions remain selectable
by their existing ID and are marked `definition_source: preserved_working_record`.
Their saved Git reference, inputs and review decisions are retained.

## Update the component snapshot

```powershell
python action_sync_component_catalog.py --source C:\gh\oomp_electronic_version_5
```

The default source is configured in [`project_config.json`](project_config.json)
and can point to a different location. The sync command and optional shared asset readers use that location. Updates are copied and checksum-verified in staging,
then installed as a complete snapshot. A previous snapshot is retained at
`component_catalog.previous`; archive it before another update. Inspect the
snapshot manifest and matching changes before committing an update.

Snapshot hashes describe actual imported files. The source commit is recorded
for provenance; local source modifications are not represented by that commit.
Missing component assets are listed explicitly in the manifest.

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

IC component IDs in the frozen catalogue use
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
decisions were moved; no bulk documentation or board regeneration was performed.
Saved reverse usage was relocated without recomputing matches. Twelve projects
were marked as lacking extracted data.

At the split, the isolated project suite passed 92 tests, including native KiCad
conversion and fabrication checks. Four pre-existing assertions remained: the historical
Bus Pirate J302 rotation, IC1 being unmatched despite its saved confirmed match,
an old render zoom, and an old Bus Pirate version expectation. These failures
were checked against the original code/data and retained for separate repair;
the migration does not change board geometry to satisfy them.

### IC naming — 15 November 2026

The catalogue migration moved IC packages after their functional taxonomy and
recomputed MD5/base36/BIP39 codes from canonical IDs. The snapshot manifest
retains its original provenance and records the migration.

</details>

[example]: parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/README.md
[board-image]: parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/data/generated_data/src/board_300.png
[explorer]: https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_16_channel_pwm_servo_shield_adafruit_pwm_servo_shield_current/board_explorer.html
