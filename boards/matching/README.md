# Component intake matching

Run `make.bat all` from the project root to refresh the board catalogue locally. A single project ID still works. Each board uses the same matching stage as the match action. The default local build also updates the generated CAD section, BOM, reference assets and matching tables. The assets-only mode skips matching. No clearing or force flag is needed.

## Component research handoff

Start with the [ranked YAML](../../report/component_intake_300/oomp_next_300.yaml) or give an agent the [self-contained JSON](../../report/component_intake_300/oomp_next_300_full.json). Each rank scores five points per distinct board plus one per placement. The counts measure possible coverage. Check the fitted BOM, order code and package before assigning an ID. The JSON includes source hashes, board and reference evidence, the feature audit and earlier queued definitions.

The matcher and assembly export use the same [PCB feature rules](../cad/features/working.py). Known copper lands, fixture contacts, touch electrodes, sewing contacts, solder jumpers, net ties and breakaway tabs can return `not_applicable` with a reason. A TP reference alone is insufficient. Check pad labels, dimensions, drill and layer evidence. The Eagle `TESTPOINT_SMT` library description names a purchased contact. Check its assembly status even when paste is disabled. See the [audit by reference](../../report/component_intake_300/non_populated_audit.json).

Changing these rules refreshes the matching index on the next normal build. Run `tests/test_nonpopulated_features.py` with the regression suite below.

## How a new part becomes usable

1. The [indexer](../../action_sync_component_catalog.py) reads the selected electronics checkout once per process. Only populated `parts/<id>/working.yaml` records activate targets. Definitions waiting for generation in the other repository remain inactive. The index under `build/component_catalog` belongs to this project.
2. The [matching stage](../../kicad_agents/oomp_matching_agent.py) checks exclusions, overrides and explicit library IDs first. Existing exact proposals and ordinary passive value and size rules still apply. The [intake table](intake.csv) adds package-specific aliases ahead of broad generic substitutions. Each row names the source rank in the [recommendations](../../report/oomp_electronic_component_candidates.yaml), or an existing part to rematch. Its target comes from the electronics project's `queue/project_candidates_2026_12_26/queue.csv`. The queue itself is not needed at runtime.
3. For another intake, add a row per package variant. Separate exact alternatives with `|` and use uppercase footprint names without the library prefix. Use `<BLANK>` only where there is independent identity evidence. Set the review field for ambiguous variants. The [resolver](working.py) checks the actual PCB package, contact count, mounting and supplied manufacturer, order or supplier codes. Special cases include regulator pin 4, tantalum voltage, mounting tabs and merged USB contacts. Avoid adding a global alias for a conflict on one board.
4. The match cache includes the catalogue hashes, alias table, resolver and matcher. Changes trigger a matching pass on the next normal build. File and stage hashes still protect unchanged boards. Each new process refreshes the index from disk.

An exact order means the recorded order or supplier code agrees with the catalogue. A family match uses a representative part and does not identify the purchased suffix. A candidate remains unaccepted and appears in `matches.json`, `unmatched_parts.json` and the BOM. None of these outcomes establishes hardware or assembly compatibility.

## Probable geometry

The [variant review](../../report/variant_review/README.md) covers five switch families and eight connector, diode and IC families. Only named footprints qualify. Each signal pad can differ by up to 0.30 mm per centre axis and 40% per dimension. Pin mapping, schematic evidence, mounting and family-specific checks apply independently.

The normal matching stage records the measured differences in `variant_review.deviations` in matches.json. A `probable` footprint can qualify for a representative family only. It cannot supply a JLC order code by itself. See the [agent guide](variants/AGENTS.md) for the replay. The December figures below predate these rules.

## Replay of the December intake

The baseline list was compiled at electronics revision `588a3c2cd`. The local library inspected at `e232643c9` contained 3,392 usable records. Of 285 unique intake targets, 184 were populated and 101 were still pending. This is a snapshot of the on-disk records, including local changes.

| Saved recommendations | Exact order | Family | Passive value and size | Review | Total |
|---|---:|---:|---:|---:|---:|
| 184 new parts | 186 | 821 | 140 | 642 | 1,789 |
| 5 previously available parts | 112 | 74 | 0 | 0 | 186 |

[Results by part](../../report/component_intake_replay.csv) cover the recommended placements with a live target. The replay used components from saved workbooks checked against the published analysis hashes or reference records. It exercised the shared matcher without publishing changes to the boards. The 110 recorded conflict cases remained unaccepted. Ten other references labelled PMEG4005EJ had previously received a generic BAT54W. They now require review of the SOD-323 versus SOD-323F land pattern. Those ten are outside the table.

Two isolated builds exercised `make.bat all` with existing results. The Adafruit BMP280 project (abac98) matched its confirmed BME280 and 3.3 V MIC5225. The SparkFun DAN-F10N project retained D5 for review. Both skipped matching on a second unchanged pass.

Run the regression checks from the project root.

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests/test_component_intake.py tests/test_matching_index.py tests/test_imported_footprint_matching.py tests/test_match_resume.py tests/test_modular_boards.py
```
