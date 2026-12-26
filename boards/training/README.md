# KiCad training on the Observatory host

The original two-stage release is described below. For a new foundation, coarse and refiner group, follow the [separate curriculum instructions](../../dataset_generator/fundamentals/README.md#training-later).

Keep the two batch files, kicad_trainer and the verified oomp-kicad-release folder together. The directory may be mapped to a different drive on the training computer. Use the host with the pinned Qwen3.5-9B environment on L: and the local Training Observatory running on port 8882.

1. Open **train_coarse.bat**. It runs an isolated smoke check before the main pass. The smoke check uses one actual two-image record, one optimizer step and a held-out check. It saves and reloads its own adapter. Coarse training starts fresh from the original seed only after this check succeeds.
2. Wait for the coarse run to complete. Open **train_refiner.bat** to continue from its verified adapter with a new optimizer. The refiner will not start from a missing or incomplete coarse run. No automatic launch follows the first batch.

[View the group in Training Observatory](http://aitraining.bv:8882/#/groups/oomp-kicad-7e0c5be191b471c6-v1)

| Run | Candidate training conversations | Learning rate |
| --- | ---: | ---: |
| 000077 • Smoke | 1 | 0.0001 |
| 000078 • Coarse | 104,526 | 0.0001 |
| 000079 • Refiner | 16,826 | 0.00002 |

These are pre-filter counts. Both main passes use rank-8 QLoRA on language attention with frozen vision features. One conversation per microbatch, eight per optimizer step except the final partial group. The refiner revisits routed gaps, bent traces and wires, missing vias, renamed nets and assignment problems. Images are read from Parquet. The trainer never executes KiPilot actions. Assistant replies and calls are training targets. Sequences above 4,096 tokens are skipped intact and counted.

The monitor indexes 910 board examples for browsing. The trainer verifies and caches the full release on the host under L:\oomp_lego\agent_inputs\kicad. The first run may need internet access to install missing reader or vision packages into a separate per-user folder. Keep the registered seed and its environment intact. The training scripts and output directories are bound to the registered run IDs. Use a new registration for a new experiment.

## Watching and stopping

The window shows a supervisor heartbeat every 30 seconds including during initial loading. The trainer sends independent progress updates approximately every 25 seconds after claiming the run. A heartbeat shows process liveness. Look for increasing row and update numbers to confirm progress. If another GPU job holds the queue, wait until it finishes and rerun the batch.

During fitting press Ctrl+C once and wait for an acknowledged pause at an optimizer boundary. Keep the console open until it exits. Relaunch the same batch to resume a confirmed pause. A periodic recovery checkpoint is written every 500 updates. A crash, hard stop or failed run requires inspection. Do not create a second copy of the same job.

## Results

Each run writes its own serial directory below L:\oomp_lego\generated_models. A finished run has an adapter subdirectory with PEFT weights. The monitor holds logs and evaluation evidence. The main validation panel contains up to 225 conversations. Only refinement uses the final test panel of up to 236 conversations. Greedy final-answer mismatch is strict and can penalize valid alternative routes. Completion is not a board safety check or authorization to operate live KiCad.

## Reproduction in the source project

The project keeps the launcher sources under boards/training. The index.py utility takes the release directory and an existing setup scratch folder, reads the complete Parquet release and writes catalog.json and counts.json. The registration utility uses data_not_in_git/training-setup and the E:\kicad_training release. It obtains the current API template, validates the settings, and only with --apply queues the named experiments and installs the launchers. It does not launch training. This release is already registered.
