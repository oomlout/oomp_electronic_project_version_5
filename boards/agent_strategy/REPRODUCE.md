# Reproduce the v4 diagnostics

Use a PowerShell prompt at the repository root on the prepared Windows project computer. None of these commands start a training job. The default reports are under boards/agent_strategy/results. Use a different --out directory to preserve the original results. The probe accepts a file path instead of a directory.

## Inputs

- The original foundation under data_not_in_git\huggingface\oomp-kicad-curriculum, 230 training shards. No validation or test records are selected.
- Local joint merge sample under data_not_in_git\joint-check-158saevu\release-joint-v3\sft. Its 640 total conversations include 335 training rows. The token and retrieval studies read the first training shard per subset, which covers the training portion of this small package. On a large build that same procedure is a bounded prefix sample. Never treat it as representative without checking task and family distributions.
- The saved probe exercise in data_not_in_git\pilot-test-3wz4vlls\output\review\fixtures.zip. The readback test selects a train-only open-pin example. Both KiCad exports run on disposable copies. The expected pin groups stay in the grader.
- The frozen monitor allowlist under data_not_in_git\practical-adapter\benchmark_tools\kipilot_session.py. Availability on a real server may differ. The audit includes only kct names observed in the small package, not every command available in the monitor.
- Local Qwen processor in data_not_in_git\kicad-processor. No weights are loaded. The Qwen template is run through boards.training.data.encode. Reported menu cost is a delta against the same small text conversation with no tools.

## Commands

    $py = "data_not_in_git\dataset-env\Scripts\python.exe"
    $qwen = "data_not_in_git\kicad-trainer-test\Scripts\python.exe"
    $sft = "data_not_in_git\joint-check-158saevu\release-joint-v3\sft"
    $env:HF_HUB_OFFLINE = "1"
    $env:OMP_NUM_THREADS = "1"
    $env:TOKENIZERS_PARALLELISM = "false"
    & $py -B -X utf8 -m boards.agent_strategy.inventory
    & $qwen -B -X utf8 -m boards.agent_strategy.working --sft $sft
    & $py -B -X utf8 -m boards.agent_strategy.menus --sft $sft
    & $py -B -X utf8 -m boards.agent_strategy.checks
    & $py -B -X utf8 -m boards.agent_strategy.probe --sft $sft

The last command self-tests the scorer using expected examples, wrong stop replies and unavailable tool calls. It makes zero inference requests. The following optional command requires an already-running local OpenAI-compatible Qwen endpoint and an explicit local model ID. It performs 168 text-only inference requests. It never calls MCP or KiCad and refuses to overwrite an existing result file.

    & $py -B -X utf8 -m boards.agent_strategy.probe --sft $sft --model "YOUR-SERVED-ID" --port 8000 --out decision-grades.json

The benchmark uses a loopback connection to /v1/chat/completions, a native tool parser, JSON arguments, a 384-token answer cap and chat_template_kwargs.enable_thinking=false. It expects the endpoint to serve the actual selected weights. Do not point it at a proxy for a third-party service. Record the model revision, adapter, parser, quantization and server version next to each results file. Keep the test tool bank identical across paired runs.

## Files and boundaries

| File | What it measures |
|---|---|
| results/foundation.json | Raw training counts and overlap with the frozen KiPilot profile |
| results/audit.json | Sequence lengths, label coverage and exact menu overlap by subset |
| results/lengths.json | Redacted per-row counts and missing names for the diagnostic sample |
| results/menus.json | Group-excluded retrieval, by family and task, and direct name availability |
| results/checks.json | Policy permutations, fresh exports and saved board comparison |
| strategy.json | Proposed hyperparameters and experiment gates. This is a planning file, not an Observatory launch payload. |

The nearest-neighbor diagnostic scores the next tool using an IDF-weighted word bag with prior tool and step features. It retrieves at most 16 examples outside the held group, ranks tool votes by squared cosine similarity and breaks ties by out-of-group frequency then name. Teacher-forced prefixes make this a test of availability. No learned policy is inferred. The compact schema test removes title metadata and shortens top-level documentation; production dispatch still needs the complete schema and effect checks.

The output of the saved-file test is not a board approval. Deliberately corrupted pin groups are applied to in-memory observations for checker testing only. The reference guard has no executor and is not an authorization system. The four-arm probe, the local model and both client profiles have not been run against a live model in this study.
