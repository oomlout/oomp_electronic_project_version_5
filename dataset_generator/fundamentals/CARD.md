# KiCad fundamentals with KiPilot

![Practice divider from KiCad](preview/divider.png)

This English supervised fine-tuning dataset teaches project setup, component lookup, placement, schematic wiring, visual interpretation, PCB track practice, explicit saves and recovery. Select `all`, `fundamentals` for short tasks or `starter_workflows` for three or more calls. Use `loader.records(path, split)` for decoded images, messages and the corresponding KiPilot 0.4.0 function definitions.

Each Parquet row includes an ID, scenario and family, split, subset, task, difficulty, messages, tool names, images and validation metadata. Tool arguments are serialized JSON. Bind images to user placeholders in order. Use the model's native tool template. Supervise only assistant messages including intermediate calls. Exclude validation metadata from model inputs.

## Evidence and limits

The [seed recordings](preview/recordings.json) contain selected fields from local KiCad 10.99 runs. A separate netlist export verified the saved symbols, values and pin membership for a divider, [low-pass](preview/lowpass.png) and [high-pass](preview/highpass.png) circuit. A private PCB Editor saved a single unassigned practice segment. File paths are examples. Never replay writes on a working board.

The origin field inside validation_json distinguishes recorded excerpts, recorded sheet readings, authored questions and programmatic variations. Most data is synthetic. Parameterized drawings are simplified renderings. Only the seed projects ran in KiCad. Local labels do not establish a global ground. No design has been qualified for fabrication.

All tasks from a generated project stay together in an 80/10/10 rotation. Recorded and authored examples are training-only. Templates and topologies repeat across splits. Scores measure new parameter combinations within familiar exercises. Evaluate unfamiliar designs and tool availability separately before enabling writes. Headless and graphical capabilities differ.

KiPilot tool definitions retain the bundled [license](kipilot/LICENSE.txt). See provenance/build.json for counts and SHA256SUMS for integrity.
