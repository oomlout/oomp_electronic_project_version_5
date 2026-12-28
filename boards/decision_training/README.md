# KiCad with OOMP decision training

These two releases share a pinned Qwen3.5-9B seed. Each fits its own adapter. They are alternatives and should never be concatenated. The pilot samples the same source families as the full release. Keep the held-out test split sealed.

| Release | Scope | Learning rate | Manual entry point on the training computer |
|---|---|---:|---|
| Pilot | Balanced next decisions with a limited tool menu and compatible replay | 0.00002 | E:\kicad_with_oomp\decision-v4-pilot\train_pilot.bat |
| Full | Original joint SFT conversations plus all selected contact decisions | 0.00005 | E:\kicad_with_oomp\decision-v4-full\train_full.bat |

## Operator notes

Only the batch files start work on the training host. Start the Training Observatory there first. Choose the pilot for the smaller workload. Review its result before deciding to spend GPU time on the full run. The full launcher will not read pilot weights or launch automatically. Both use the registered Qwen environment on L and the shared dataset on E. A foreground heartbeat reports progress. Use Ctrl+C once and wait for a cooperative pause. Relaunch the same batch to resume that pause.

Each release has a COMPLETE.json receipt, a training-input directory with a dataset card, a separate private source archive, and setup files with the HTTP requests and receipts. The full edition preserves layout preference pairs separately. Neither run fits a preference objective. The monitor browser shows a small sample. The launcher reads the Parquet release.

The manual runs use one pass, rank 8 QLoRA, frozen vision and base weights, one row per microbatch and eight microbatches per optimizer update. The 4,096-token cap drops long records intact. Published row counts are before this filter. The pilot saves recovery state every 64 updates and the full run every 500. Both defer validation to the end of training with up to four examples per task. This differs from the exploratory strategy's 64-update evaluation schedule. There is no automatic safety assessment, checkpoint selection or deployment. A future operator should separately assess unsafe edits, verified board state and retention before using an adapter with live tools.

## Reproducing the build

Run from the repository root with the existing dataset Python environment. The dependency paths are in sources.py and decisions.py. Inputs include the archived joint release on E, the OOMP library snapshot, KiCad CLI 10.99, and a local joint v3 tool definition snapshot. Only the tool definitions are read from that snapshot. The resulting training-input/kipilot files include the schema snapshots. The monitor and seed manifests are needed only for registration.

~~~powershell
$env:CUDA_VISIBLE_DEVICES = '-1'
$env:HIP_VISIBLE_DEVICES = '-1'
$env:ROCR_VISIBLE_DEVICES = '-1'
$env:HF_HUB_OFFLINE = '1'
$python = 'data_not_in_git\dataset-env\Scripts\python.exe'
& $python -B -X utf8 -m boards.decision_training.sources --pilot
& $python -B -X utf8 -m boards.decision_training.working pilot
& $python -B -X utf8 -m boards.decision_training.register pilot
& $python -B -X utf8 -m boards.decision_training.sources
& $python -B -X utf8 -m boards.decision_training.working full
& $python -B -X utf8 -m boards.decision_training.register full
~~~

The sources command builds unpowered schematic fixtures in data_not_in_git/agent-v4/contacts. KiCad XML supplies the actual reference and pin groups. Each retained group matches its construction and unrelated pins remain isolated. Some training prompts then describe hypothetical omissions or lost replies. Contact diagrams are synthetic. The XML does not establish electrical correctness, board quality, or successful execution of a proposed tool call.

The working command creates immutable release files. The register command writes a launcher and registers a dataset and a queued run through the monitor API without importing the trainer. Existing completed releases and previously registered run plans are reused. To change an input or method, assign a fresh work cache and release path first. Preserve previous registrations and their artifacts. Never publish the private source ZIP, setup or training host files with the dataset.
