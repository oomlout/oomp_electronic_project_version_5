# Process the audited source handoff

Run [action_process_only.bat](../../../action_process_only.bat) from PowerShell with `./action_process_only.bat`. The default **commits and pushes to origin/main**. Preview first with `./action_process_only.bat --dry-run`.

The processor verifies the intake handoff checksum and ledger, keeping legacy recovery on its own ledger. It uses one worker and leaves the existing expansion supervisor alone. Avoid running other generators at the same time.

The terminal streams stage details and shows progress within the current pass. The remaining count includes boards still to check. The rate and time estimate use the last 20 successful board durations, including resumed checkpoints. They exclude Git syncs, index updates and subsequent passes.

1. Check source bytes, populate each board, convert or preserve its CAD and match against OOMP. A board can pass with unmatched components. See [matching coverage](../../../report/matching_coverage.md).
2. For boards that passed, build and validate linked CAD, generate 2D assets, PDFs, readers' and AI READMEs and MCP views. Check the future render request. There is no Blender, 3D rendering or AI review in this run.

## Git milestones

Each pass separately counts 100 successful boards, then opens [the staged sync](../../../action_commit_in_stages.ps1) in a visible PowerShell window and waits. The last group can be smaller. Failed boards do not advance the count. An active Git sync or a failed push leaves a pending milestone for retry. Restart the same command to retry any remaining syncs.

New commits include the selected board definitions, originals, normalized outputs, board YAML and READMEs, and the matching index. This includes any manual changes in those paths. Other staged changes stay staged. As with any push, existing local commits on main also go to origin.

## Controls and recovery

| Option | Effect |
| --- | --- |
| `--dry-run` | Check the queue and CLI paths without writing outputs or running Git |
| `--limit 5` | Select the first five handoff rows |
| `--match-only` | Stop after the matching pass |
| `--no-sync` | Disable Git and leave work from this run unqueued for push |
| `--stop` | Request a stop from another terminal at the next safe boundary |
| `--retry-failed` | Retry previously failed boards and skip successful checkpoints |

Logs and receipts live under `data_not_in_git/processing/`. Read `progress.log` and the per-board `match/<key>.log` or `build/<key>.log`. Each pass records successful pushes in `synced.json`. Rerun to resume. This is a handoff processor, so use the normal incremental build to refresh completed boards after later library or generator changes.

The processor pauses below 5 GiB free. Exit 0 means the requested passes finished, 1 indicates errors or pending sync, and 130 indicates a pause.
