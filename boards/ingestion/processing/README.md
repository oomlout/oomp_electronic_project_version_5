# Process the audited source handoff

Run [action_process_only.bat](../../../action_process_only.bat) from PowerShell with `./action_process_only.bat`. The default **commits and pushes to origin/main**. Preview first with `./action_process_only.bat --dry-run`.

The processor verifies the intake handoff checksum and ledger, keeping legacy recovery on its own ledger. It uses one worker and leaves the existing expansion supervisor alone. Avoid running other generators at the same time.

The terminal streams stage details and shows progress within the current pass. The remaining count includes boards still to check. The rate and time estimate use the last 20 successful board durations, including resumed checkpoints. They exclude Git syncs, index updates and subsequent passes.

1. Check source bytes, populate each board, convert or preserve its CAD and match against OOMP. A board can pass with unmatched components. See [matching coverage](../../../report/matching_coverage.md).
2. For boards that passed, build and validate linked CAD, generate 2D assets, PDFs, readers' and AI READMEs and MCP views. Check the future render request. There is no Blender, 3D rendering or AI review in this run.

## Git milestones

Each pass separately counts 100 successful boards, then opens [the staged sync](../../../action_commit_in_stages.ps1) in a visible PowerShell window and waits. The last group can be smaller. Failed boards do not advance the count. An active Git sync or a failed push leaves a pending milestone for retry. Restart the same command to retry any remaining syncs.

New commits include the selected board definitions, originals, normalized outputs, board YAML and READMEs, and the matching index. This includes any manual changes in those paths. Other staged changes stay staged. As with any push, existing local commits on main also go to origin.

## Automatic scratch cleanup

New matches write [one plain YAML file per component](../../matching/component_records/README.md) with shared definitions for duplicates. Run `action_migrate_components.bat` before restarting this processor to convert existing workbooks. Verified migrations can reuse successful checkpoints when the only change is the export format. The processor still checks the CAD, component library, matcher and output hashes. It leaves compression off.

The normalized runner keeps at most one managed processing attempt per board. When a replacement takes the board lock it retires the previous failed attempt immediately. A successful conversion or README update removes its staging folder. Once a match is published, the runner checks the report hash, analysis, component manifest, stage inputs and extraction hash. It removes the work copies of the CAD, extraction and publication backups. The previous verified analysis remains available until the replacement is published.

The durable files live in each board’s `data_not_in_git/analysis/`. The checkpoint records settings, source and sheet hashes, the original job inputs and an evidence fingerprint. The generated analysis, per-component YAML and available model bindings support linked CAD, review, rendering and unchanged reruns. Render caches, source files, published outputs and logs have their own lifetimes. Historical review notes and overrides can be found in `review_notes/`.

If ownership or verification fails, cleanup logs the reason and leaves the affected workspace for inspection. To catch up on the handoff run `./action_process_only.bat --cleanup-only`. This leaves the stop flag alone and skips Git, production and rendering. The 5 GiB production reserve still applies when resuming.

For all published projects, preview with `.venv/Scripts/python.exe -B -m boards.ingestion.processing.retention.sweep --compact` and add `--apply` to execute. Without `--compact` this only retires superseded workspaces. An active processor’s handoff is excluded from compaction. The one-time upgrade command `--after-processor --apply` waits for that processor’s lock to be released and handles only the handoff. Each sweep writes a per-board JSONL audit in `data_not_in_git/processing/retire-*.jsonl`.

## Controls and recovery

| Option | Effect |
| --- | --- |
| `--dry-run` | Check the queue and CLI paths without writing outputs or running Git |
| `--cleanup-only --dry-run` | Count eligible workspaces without removing them |
| `--cleanup-only` | Retire verified workspaces from successful matches |
| `--keep-scratch` | Keep the latest match workspace for debugging |
| `--limit 5` | Select the first five handoff rows |
| `--match-only` | Stop after the matching pass |
| `--no-sync` | Disable Git and leave work from this run unqueued for push |
| `--stop` | Request a stop from another terminal at the next safe boundary |
| `--retry-failed` | Retry previously failed boards and skip successful checkpoints |

Logs and receipts live under `data_not_in_git/processing/`. Read `progress.log` and the per-board `match/<key>.log` or `build/<key>.log`. Each pass records successful pushes in `synced.json`. Rerun to resume. This is a handoff processor, so use the normal incremental build to refresh completed boards after later library or generator changes.

The processor pauses below 5 GiB free. Exit 0 means the requested passes finished, 1 indicates errors or pending sync, and 130 indicates a pause.
