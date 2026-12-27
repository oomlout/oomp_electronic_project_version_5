# KiCad fundamentals and starter workflows

## Build on the dataset drive

Double-click `E:\kicad_training\action_generate_fundamentals.bat` to use the existing 131,062-conversation design release on the share. Keep the window open until both stages finish. The builder prints progress and a heartbeat every 30 seconds. It writes the 75,016-example standalone release to `course-YYYYMMDD-HHMMSS-basics` and the combined 206,078-example training bundle to `course-YYYYMMDD-HHMMSS`, beside the batch file. Use the latter folder for registration later. Existing releases and training launchers stay in place.

The batch and its `fundamentals_builder` folder travel together. On this computer it can reuse the existing generator environment. On a different Windows host it needs the Python 3.12 launcher and first-time package installation. To check the setup without building, run `E:\kicad_training\action_generate_fundamentals.bat --check`. For a fresh installation on a different copy of the same design release, run `python -m boards.curriculum.install_builder PATH_TO_DATASET_FOLDER` from the checkout using the generator environment.

## Build from this checkout

Run [action_generate_fundamentals.bat](../../action_generate_fundamentals.bat) from the repository root. It builds a standalone dataset and a separate training bundle alongside it under `data_not_in_git\curriculum`. It reads the existing design release from `data_not_in_git\huggingface\oomp-kicad-design`. It never queries KiCad or the training service. No model is required. The first setup needs Python 3.12 and the pinned [dependencies](../requirements.txt).

## Local commands

```bat
action_generate_fundamentals.bat --basics-only --projects 10 --output data_not_in_git\curriculum\sample
action_generate_fundamentals.bat --basics-only
action_generate_fundamentals.bat
```

These are alternatives. Choose a new directory on every run. Supply --design to select another existing design release, or --practice to merge a previously generated fundamentals release. The default of 3,750 projects makes 75,016 conversations, including 16 seed and authored examples. The small sample makes 216.

The standalone folder has two Hugging Face subsets, embedded PNGs, the [dataset card](CARD.md), grouped splits, a loader, KiPilot definitions and checksums. Only that folder is intended for dataset distribution. Keep the combined training cache private. It omits the original release's publication materials. Build counts distinguish recorded excerpts, recorded sheets, authored examples and parameterized variants. No OOMP tools appear in the action vocabulary.

## Optional live recording

```bat
action_kicad_practice.bat --export data_not_in_git\practice\fresh
action_generate_fundamentals.bat --basics-only --projects 10 --seed data_not_in_git\practice\fresh
```

The recorder expects KiCad 10.99 with IPC enabled in the existing PCB Editor configuration, the Device symbol library and the KiPilot 0.4.0 executable under data_not_in_git\kipilot-mcp\win64\<version>. KICAD_CLI overrides the path to kicad-cli.exe. Run it on Windows with a desktop session. Leave the temporary PCB Editor window alone while it works. The batch runs three private API servers in sequence and opens a separate editor on a copy of a blank practice board. A private IPC endpoint and the exact board filename and path are required before routing. The recorder only sends fixed exercises. It never accepts model-generated commands.

Each lab directory retains raw local observations and saved files. Netlist XML verifies the values and four pin assignments. The PCB parser checks layer, width and endpoints. The export contains filtered observations and real schematic crops with portable path examples. Keep raw lab logs local. Tool changes or an unexpected success on a known unsupported call require reviewing the exercise. To skip the editor run python -m boards.practice.working without --headed.

## Training later

The combined bundle contains training-input and setup. The latter includes curriculum.json and the monitor catalog. Generation stops before registration. After reviewing the bundle, run the following from this checkout with the appropriate monitor files available. Replace COURSE with the dedicated course directory. The --apply command registers a **new group** and installs its launchers. It does not start training.

```bat
data_not_in_git\dataset-env\Scripts\python.exe boards\training\register.py --curriculum "COURSE" --apply
```

Keep the whole registered folder together when transferring it to the training host. Use its batches in order. Each prints a heartbeat every 30 seconds and supports the [existing pause procedure](../../boards/training/README.md).

| Launcher | Training input | Initial adapter | Learning rate |
| --- | --- | --- | --- |
| train_foundation.bat | Independent image smoke check, then fundamentals and starter workflows | Fresh Qwen3.5-9B adapter | 0.0001 |
| train_coarse.bat | All original design training examples plus one practice row per four designs | Verified foundation | 0.00005 |
| train_refiner.bat | Focused design tasks plus one practice row per nine designs | Verified coarse | 0.00002 |

Practice samples are drawn without replacement with a fixed seed, up to the available number. Each stage resets the optimizer and runs once. Supervise all assistant calls and replies. The existing 4,096-token filter skips whole oversized conversations. Only the refiner checks the held-out test panel. A saved adapter still requires engineering evaluation.

## Evaluate tool use independently

The trainer measures assistant-token loss and final answers. The optional benchmark checks intermediate tool choice and exact JSON arguments with correct prior observations supplied. Run these commands using the dataset Python environment. Replace SAMPLE with a standalone or combined input folder.

```bat
python -m boards.practice.benchmark SAMPLE --export questions.jsonl
python -m boards.practice.benchmark SAMPLE --score predictions.jsonl
python -m pytest tests/test_fundamentals.py tests/test_dataset_generator.py -q
```

Generate one prediction per question with the same id, name and arguments object. The export includes messages, function definitions and base64 PNGs, with no answer for the current step. Scoring reports missing predictions, exact matches, tool selection and lost preview flags. It never executes predictions. The default panel uses up to five validation conversations per task. Reserve --split test for the final comparison. Different valid action sequences may score poorly. Assess autonomous success on novel boards separately.
