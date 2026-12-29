# Local build of recovered KiCad projects

Use this after [standalone symbol recovery](../recover/README.md) when production has been requested. The cohort comes from the reconciled pin matches and the separately verified fiducial-only list. The original expansion supervisor stays paused. All output is local.

## Scope and evidence

- An alternate library is a derived input. Keep it in the board definition's `recovery/` directory with its evidence. The original directory holds pinned upstream files and their source manifest. Do not upload a recovered cache as an original.
- Conversion checks the recovery hashes, source bytes, numbered terminals and connected groups. The only additional pads accepted are unconnected number 1 pads explicitly named Fiducial_Mark on the corresponding footprint. Keep real net changes and missing outlines blocked.
- Two specific PCB hashes use a KiCad 10 format conversion and exact geometry comparison. One restores the literal source coordinate of a mounting hole. The other upgrades the native reference fields. Both run in disposable directories.
- The normal match record supplies the OOMP_ID properties. Those links and physical library replacements are counted separately. The independent audit reads back both sets of OOMP_ID properties. A project with zero accepted matches should have no links.
- A board pattern or group of modules in the local report is a proposal. Do not promote it into the shared catalogue automatically.

## Running in PowerShell

Use the checkout root and its KiCad Python environment. Check each exit code before the next command. The first two commands are for initial installation only. Skip them when resuming production on an installed cohort.

```powershell
$env:KICAD_CLI = "$env:LOCALAPPDATA\Programs\KiCad-Python\10.0.8\bin\kicad-cli.exe"
$env:KICAD_STABLE_CLI = $env:KICAD_CLI
$env:PYTHONUTF8 = '1'
$python = (Resolve-Path .venv\Scripts\python.exe).Path
& $python -B -m boards.ingestion.legacy_recovery.production.intake --limit 5 --preview
& $python -B -m boards.ingestion.legacy_recovery.production.intake
& $python -B -m boards.ingestion.collect.audit
& $python -B -u -m boards.ingestion.legacy_recovery.production.working match
& $python -B -u -m boards.ingestion.legacy_recovery.production.working build --workers 2
& $python -B -m boards.ingestion.legacy_recovery.production.coverage
& $python -B -m boards.ingestion.legacy_recovery.production.review
& $python -B -m boards.ingestion.legacy_recovery.production.verify
& $python -B -m boards.ingestion.legacy_recovery.production.report
```

The dashboard and logs are under `data_not_in_git/legacy_symbols/recovery/production/`. Use the report command with `--watch` in another terminal for minute-by-minute updates. Run it again after verification and review to include those results.

- Create a file named `stop` in that production directory to pause before another board. Rename it before restarting. A stage-local stop file only affects that stage.
- A new run skips completed receipts. Use `--retry --only <key>` for a failed, repaired board. Keep the append-only event records. A stage can finish with board errors, so inspect the report as well as the process exit code.
- Use the standard board build for later input changes. A receipt for a past run is historical evidence. Never reuse a stale receipt as validation of a changed output.
- The build stage skips unmatched jobs without a successful match receipt. Run it again if matching finished later. This pipeline neither renders in 3D nor invokes Git synchronization.
