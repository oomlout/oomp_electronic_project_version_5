# Component records

A match writes one plain YAML file per physical reference or mounting-hole item in `workbook/data/generated_data/components/`. For example, `C1.yaml` holds the definition and `C2.yaml` can declare `inherits: C1.yaml`. The board analysis and the unmatched report point to the file using `generated_file`. Non-populated features stay in the board analysis.

The first matching reference in natural order owns the shared footprint-local measurements and the original OOMP library YAML, including comments. Matched duplicates must agree on OOMP ID, value, footprint, schematic symbol, manufacturer, part number, pad numbering and local measurements. Unmatched records can share identical geometry when the value, footprint and symbol are known and there are no candidates. This never upgrades a match.

Each reference keeps its own schematic units, pins, nets, coordinates, placed measurements, match reasons and connectivity checks. PCB bounds exclude footprint text. Schematic sizes use embedded symbol graphics and exclude pins, properties and text.

## Read a complete record

```python
from boards.matching.component_records.working import read_component

component = read_component("workbook/data/generated_data/components/C2.yaml")
print(component["reference"], component["oomp"]["status"])
```

The reader resolves one sibling file, verifies its SHA-256 and checks the identity. It restores local measurements under `pcb.size` and returns the library snapshot as `oomp_working_yaml` when available. Move the parent with any child. A missing, changed, indirect or chained parent is an error.

The board-level manifest tracks the generated YAML hashes. An unchanged rerun leaves each file untouched. Old workbooks and manually edited files are preserved. Board-level analysis, matching reports and checkpoints still use JSON where required by the current CAD and render tools.

## Migrate existing projects

Run [action_migrate_components.bat](../../../action_migrate_components.bat) from the repository root. This local job handles the active workbook for each published match. It does not run ingestion, matching, rendering or Git. Use the separate production launcher afterwards for projects that only have source definitions.

| Command option | Behaviour |
| --- | --- |
| `--dry-run` | Show totals and the next three pending projects |
| `--limit 5` | Migrate the next five pending projects |
| `--workers 1` | Use one worker instead of the default two |
| `--only <substring>` | Restrict the pending selection by project ID |
| `--stop` | From a second terminal, stop after the current group finishes |

Run the same command again to resume. The plan, per-project receipts and `events.jsonl` live in `data_not_in_git/component_rollout/`. Exit 1 indicates errors and exit 130 indicates a requested pause or less than 5 GiB of free space.

The migration checks the published analysis hash, builds and verifies the replacement YAML and then retires the known generated files. Unrecognised or newer files stay in `components.before-yaml`. Historical runs remain separate. If the hash-matched input exists only under the intake checkout, the migration copies the analysis and generates the records in the live board folder. For older board analyses, resolve `generated_directory` through the `legacy_paths` map in `generated_manifest.json` to find the new filename. The saved board analysis keeps its original hash.
