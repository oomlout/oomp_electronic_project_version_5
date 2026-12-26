# Reading and evaluating KiCad conversations

## Storage and splits

There are 196 Zstandard-compressed Parquet shards. Each path follows `data/<subset>/<split>-<five-digit shard>.parquet`. The default configuration `all` and the seven individual configurations share these files. Every configuration has `train`, `validation` and `test`. Images are embedded in Parquet with the Hugging Face Image feature. No custom dataset loading code or remote image server is required.

One row represents one conversation. It may contain several supervised turns. Never randomly repartition individual rows if using the published evaluation protocol.

| Field | Representation | Meaning |
|---|---|---|
| `id` | string | Stable 24-character identifier derived from the board, subset, task and messages. It does not hash the image bytes. |
| `board_id` | string | Join key for [the board manifest](provenance/boards.jsonl). |
| `family` | string | Shared split group. A board may have many examples. |
| `split`, `subset`, `task` | strings | Evaluation boundary, broader training subset and individual exercise type. |
| `difficulty` | int8 | Generator-assigned complexity from 1 through 5. No measured model performance is implied. |
| `messages` | list of records | Ordered dialogue with role, content and optional call data. |
| `tool_names` | list of strings | Ordered selection from the shared schema bank. Some choices are distractors. |
| `images` | list of images | Zero, one or two PNGs. With standard Datasets decoding these become Pillow images. |
| `validation_json` | string | JSON object for scoring, sometimes empty. Keep it out of the conversation. |

A message contains `role` and `content`. A tool-calling assistant turn has empty content and a `tool_calls` list. Each call contains `id`, `type` and `function`. Function `name` identifies the tool and `arguments` is a JSON-encoded string. The observation has role `tool`, matching `tool_call_id` and a JSON string in `content`. Fields that do not apply can be null. The last assistant message is a text answer or a tool call. No success observation is added for a proposed edit.

## Local setup

The loading examples were tested with Python 3.12, `datasets==4.4.1`, `pyarrow==22.0.0` and `Pillow==12.1.1`. The lightweight [local reader](examples/loader.py) only requires PyArrow and Pillow. Its `subset=None` reads the whole split. For Hub use the configuration name `all` instead.

```python
from datasets import load_dataset
from pathlib import Path
import json

bank = json.loads(Path("kipilot/tools.json").read_text(encoding="utf8"))
by_name = {entry["function"]["name"]: entry for entry in bank}
ds = load_dataset(str(Path.cwd()), name="all", split="train", streaming=True)
row = next(iter(ds))
tools = [by_name[name] for name in row["tool_names"]]
assert sum(m["content"].count("<image>") for m in row["messages"]) == len(row["images"])
for message in row["messages"]:
    for call in message.get("tool_calls") or []:
        arguments = json.loads(call["function"]["arguments"])
        print(call["function"]["name"], sorted(arguments))
```

When streaming remotely, fetch the tool bank at the same revision using `hf_hub_download(repo_id=source, repo_type="dataset", filename="kipilot/tools.json", revision=revision)`. Pass the same `revision` to `load_dataset`. The loader example builds an in-memory record and does not execute any tools.

## Training choices

Map the image markers in user content to the ordered image list. For a model using structured multimodal input, replace the markers with image content blocks and the remaining text with a text block. Do not include both the raw markers and extra image content blocks. Some chat templates expect decoded argument dictionaries and others expect JSON strings. Check the final tokenized template on a multi-turn example before a long run.

For teacher forcing, use causal masking and score the assistant body of each reply, including function arguments and the end-of-turn marker. Exclude the tool schemas, user, system, observations, images and padding from loss. If a prompt exceeds the context budget, filter or rebuild the whole exercise. Cutting a conversation in the middle of a call can create invalid supervision.

The optional two-pass recipe uses all 104,526 training records for broad coverage, then revisits a subset of 16,826 of those same training records at a lower learning rate. Counts precede any model-specific token filtering. The second pass does not add new examples.

```python
focus = {
    "wire_bend", "route_bend", "via_gap", "route_gap", "masked_assignment",
    "compare_renamed", "compare_extra_pads", "compare_unassigned",
    "compare_multiple_pcb_nets",
}
refinement = ds.filter(lambda example: example["task"] in focus)
```

## Optional overlap filter

For a conservative evaluation, exclude every ID listed in [overlap.csv](provenance/overlap.csv). A validation row is flagged if it repeats a training PNG or a complete training dialogue with its ordered images. A test row is checked against both earlier splits. The four indicator columns allow separate filtering by cause. The comparison includes responses and ignores tool menus. It does not detect all repeated prompts. Identical images may also support different tasks.

```python
import csv
from pathlib import Path
from datasets import load_dataset

with open("provenance/overlap.csv", encoding="utf8") as file:
    excluded = {r["id"] for r in csv.DictReader(file)}
held_out = load_dataset(str(Path.cwd()), name="all", split="test", streaming=True)
filtered = held_out.filter(lambda row: row["id"] not in excluded)
```

The conservative filter leaves 10,570 validation and 11,088 test rows. It can alter the mix of tasks and board families. Use it consistently when comparing models.

## Evaluation

| Task group | Suggested checks |
|---|---|
| Symbol and signal lookup | Compare the actual reference, pin strings and peer set. Treat alphanumeric pin labels as strings. |
| KiPilot navigation | Compare the selected tool, schema validity and required argument values. Report invalid or missing calls separately. |
| Schematic reconstruction | Compare symbol values and sheet identity. For wires, allow reversed segments while preserving connectivity and junction semantics. |
| PCB measurement | Compare the sum of planar segment lengths in millimetres. Via transitions are counted separately. |
| PCB repair | Compare net, layer, width, endpoints, drill and via diameter when applicable. Assess route validity separately from exact geometric agreement. |
| Cross-domain tasks | Resolve a net using terminal membership even when the names differ. Check final action and intermediate lookups separately. |
| Review | Distinguish injected faults from source discrepancies. A source discrepancy can reflect import or footprint conventions. |

Report the evaluation population, excluded cases, valid-call rate and task-level scores. For generation, record tool templates, decoding settings and token budget. A strict text match can reject equivalent output. Exact duplicate inputs and schematic artwork can recur across families. See [the audit](provenance/statistics.json) for exact counts. For a stricter benchmark, remove overlap with training before scoring and disclose the changed denominator.

The evaluation answers are included in this dataset. Do not use the full dialogue, validation field or worked example as a hidden benchmark. Any live testing should use an isolated copy, explicit permissions, and independent checks of the result.
