# Legacy symbol recovery

Use this on missing legacy caches after the library inventory and universal symbol index have run. The existing inventory lives in `data_not_in_git/legacy_symbols`. Keep the pinned Git trees, requests, coverage, universal leads, SQLite index and its source libraries available. The first command can fetch missing original files from the pinned upstream revision.

From the checkout in PowerShell, with the KiCad CLI used for this run installed locally, run these stages in order. Check each exit code before continuing.

```powershell
$env:KICAD_CLI = "$env:LOCALAPPDATA\Programs\KiCad-Python\10.0.8\bin\kicad-cli.exe"
$python = (Resolve-Path .venv\Scripts\python.exe).Path
& $python -B -m boards.ingestion.legacy_recovery.recover.working
& $python -B -m boards.ingestion.legacy_recovery.recover.review
& $python -B -m boards.ingestion.legacy_recovery.recover.verify
& $python -B -m boards.ingestion.legacy_recovery.recover.marks
```

Use `working --first` for the same-revision group alone. A file named `stop` in the recovery directory pauses the main pass before the next new board. Rename the marker and repeat the command to resume. Completed packets are checked by identity and hash. Investigate drift before retrying. Keep earlier results intact and use separate recheck folders for revised algorithms.

## Reading the results

Open `data_not_in_git/legacy_symbols/recovery/README.md`. Use `results.json` for the reconciled status and `events.jsonl` for attempt history. The first-pass ledger excludes later rechecks.

* Each inspection packet separates original bytes from recovered libraries. A full legacy cache is supplied only when all definitions came from legacy records. A mixed library's `legacy-members.lib` is incomplete by design.
* `pin_match` requires the same component references, numbered terminal sets and multi-terminal groups on both sides. Net names may differ. The standalone check reopens the schematic without adjacent libraries and records the comparison in `standalone.json`.
* `net_match_review` still needs pad or reference review. The fiducial subset must have only unconnected pad 1 on explicitly named Fiducial_Mark footprints. See `fiducial_review/README.md` and `marks_checked.json`.
* Conflicts, conversion failures, missing names, hierarchies and empty root sheets stay separate. Inspect the reason or comparison before attempting another recovery.

Use each packet's `evidence.json` for library hashes, exact requested names, selected sources and competing definitions. A matching netlist cannot establish artwork, electrical pin types, original edition or hardware operation. Never substitute an inferred symbol, overwrite the original sheet, or count these inspection copies as ingested projects.
