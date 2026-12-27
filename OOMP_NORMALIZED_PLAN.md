# Plan for normalized board projects

The editable input now lives in [config/part_details](config/part_details/README.md).
Each board owns its source files and a CAD-derived section of `working.yaml`.
See [the current build guide](BUILDING.md#local-board-builds) for the implementation.

Each `parts/<board-id>/` gets the same four public folders under `oomp_normalized/`. Beside them, `data_not_in_git/` holds the full local analysis. This keeps the verbose records available for inspection and gives a fresh checkout everything needed to open the published designs and browse the results.

```text
parts/<board-id>/
    working.yaml                         existing board identity and generator settings
    README.md                            board overview, previews, match results and fabrication status
    oomp_normalized/
        original/
        original_converted/
        oomp/
        presentation/
    data_not_in_git/
        extraction/
        matching/components/<ref>/
        conversion/
        rendering/
        verification/
```

The proposed Git ignore pattern is `/parts/*/data_not_in_git/`. Keep the existing `/build/` behaviour for collection-wide queues and checkpoints. Hand-edited match decisions, blocked references, source pins and generator settings stay in versioned inputs. Generated copies of those settings can accompany the local analysis.

## What belongs in each folder

| Folder | Contents and rules |
| --- | --- |
| `original/` | Preserve the selected upstream design in its native format. Use the basename `working` for the main files, such as `working.brd` and `working.sch` for Eagle. Include required sheets, libraries, tables and other dependencies in their original relative layout. Record the upstream repository, revision where known, original path, normalized path and file checksum in `source_manifest.yaml`. Preserve original bytes. If an internal reference makes a rename unsafe, keep the required filename and identify the entry point in the manifest. For a board with multiple same-extension sources, retain distinct paths and identify the primary file. |
| `original_converted/` | The editable KiCad baseline before OOMP substitutions. Use `working.kicad_pro`, `working.kicad_pcb` and `working.kicad_sch` where available. Include referenced sheets, imported symbols, footprint libraries and project-relative library tables. For native KiCad input, materialize a usable baseline directly. Record the input fingerprint and how the baseline was produced. For a board-only source, record the missing schematic explicitly. |
| `oomp/` | A separate editable KiCad design derived from the baseline. Use the same `working.*` naming and include the libraries the design needs to open on another machine. Keep a compact `matches.json` keyed by reference, with status, OOMP ID, decision reason, and the catalogue fingerprint used for the run. Distinguish an accepted identity from a successful library substitution. Preserve the original symbol or footprint when the substitution cannot be verified. Record conversion differences and protect manual edits on regeneration. |
| `presentation/` | The board-root README displays the preview and links to the assets in this folder. Include `part_counts.json`, `board_explorer.html`, the interactive HTML BOM, final images and drawings, their required assets, and a concise unmatched-parts report. Keep all links and browser assets usable from a fresh checkout. Editable CAD, libraries and fabrication files belong outside this folder. |
| `data_not_in_git/` | Keep the verbose material: full extraction JSON/YAML, the existing component tree with per-reference PCB, schematic, size and OOMP records, ranked candidates, detailed conversion and placement traces, intermediate renders and verification logs. Give each run a board ID and input/catalogue fingerprints so an agent can correlate a local trace with the published match. Keep the existing collection match journal discoverable by board ID. |

For the counts, report **PCB footprints, eligible component references, matched references and distinct matched OOMP IDs** separately. For example, four placements of the same capacitor are four references and one distinct OOMP ID. Report excluded artwork separately and show the denominator used for the match percentage.

For generated downloads, put a published manufacturing bundle under `oomp/production/` and link to it from the presentation, recording which PCB revision produced it. Keep the intermediate assembly GLB local. If a finished, viewable 3D model becomes a published deliverable, publish it under `oomp/models/` and link to it from the presentation. Neither rule requires changing how the renderer selects parts.

## How a board moves through the generator

1. **Intake** writes or verifies `original/` and its source manifest. An ordinary documentation rebuild reuses the saved source.
2. **Conversion** produces or verifies `original_converted/`. Open the baseline with its own project-relative libraries and check the board and schematic references before matching.
3. **Extraction and matching** read the baseline, write the full evidence to `data_not_in_git/`, and publish the compact reference decisions in `oomp/matches.json`. The no-render launcher can finish here after updating match counts and the report. Record which stage produced each output so a match-only run cannot imply that CAD conversion or rendering has finished.
4. **OOMP conversion** applies verified substitutions to the separate `oomp/` design and records which ones succeeded. Check pads, nets and references against the baseline. Record the input path and fingerprint for each later BOM, drawing, render or fabrication export so its design of origin is clear.
5. **Presentation** publishes the human-facing assets together. Generate relative links and include a status for unavailable outputs. Check for stale assets when source or match fingerprints change. Preserve the existing board-at-a-time scheduling and per-stage resume behaviour.

## Migration

1. Introduce one board-path definition shared by writers, readers and checkpoint checks. Map the current canonical KiCad files to `original_converted/`, the guarded design under `data/oomp_design/` to `oomp/`, and each item in `data/generated_data/` according to its consumer. That directory currently mixes public drawings, review decisions and verbose records, so moving it wholesale would break links and could hide inputs.
2. Pilot on a copy of **SparkFun MiniGen**. Generate the new layout beside its existing outputs. Compare the new per-reference decisions, counts and reasons against the same source, rules and catalogue. Inspect an individual unmatched part in both the short public report and the full local trace.
3. Test usability in a fresh checkout with the ignored directory absent. Open both KiCad designs, verify sheet and library resolution, open the README, explorer and interactive BOM, inspect a component, and follow every image and download link. Run matching twice to verify cache reuse. Change a match override to verify invalidation. Confirm `git check-ignore` includes local analysis and excludes every required public asset from the ignore rule.
4. Exercise native KiCad, a multi-sheet design, a board-only design, an unmatched part and a protected edited design. Update navigation, component-usage links and manifests. Keep a lightweight redirect at the old explorer URL and a root README link for existing bookmarks.
5. Roll out in batches. Record migrated boards and validation failures. Retire legacy generated paths only after the new outputs pass and any original or hand-edited material has been accounted for. Existing files stay in place during planning and pilot comparison.
