# Reading KiCad tool conversations

The release has 297 Parquet shards across nine task directories. Every configuration exposes `train`, `validation` and `test`. The dataset card defines aggregate views without copying shards. Files under `examples/` are illustrative and are excluded from training splits.

## Row schema

| Field | Stored value | Interpretation |
|---|---|---|
| `id` | string | Unique row key. Keep it as a string. Practice and design IDs have different formats. |
| `board_id` | string | Join to [designs](provenance/boards.jsonl) or [practice groups](provenance/practice.jsonl). |
| `family` | string | Group used to keep related examples together during partitioning. |
| `split` | string | Original partition. Preserve this when building smaller datasets. |
| `subset` | string | One of the nine task directories. Aggregate views preserve this value. |
| `task` | string | One of [48 exercise types](provenance/task_counts.csv). Practice names begin with `basic_`. |
| `difficulty` | int8 | Heuristic level from 1 to 5. Practice uses 1 to 3 based on call count. Difficulty has no empirical calibration across subsets. |
| `messages` | list of structs | Ordered transcript. A row can end in an assistant function call or a text answer. |
| `tool_names` | list of strings | Ordered menu, including distractors. Resolve each against [tools.json](kipilot/tools.json). |
| `images` | list of Image | Zero to two embedded PNGs. Raw storage uses `bytes` with a null `path`. Standard Datasets decoding returns Pillow images. |
| `validation_json` | string | JSON metadata, which may reveal the solution. For practice it includes origin, task and step count. Design fields depend on the task. |

Each message has `role`, `content`, a nullable `tool_call_id` and a nullable or empty `tool_calls` list. A call has an `id`, `type=function` and `function` containing `name` and JSON-encoded `arguments`. Join tool responses to the original call using `tool_call_id`. Preserve the exact strings, net names, layer names and returned IDs. Coordinates and widths with the `_mm` suffix are in millimetres.

## Read one complete example

The following uses Python 3.12, PyArrow 22 and Pillow 12. The separate Datasets example in the [card](README.md) uses Datasets 4.4.1. Run from a downloaded repository root.

```python
from examples.loader import records

row = next(records(".", split="train", subset="schematic_to_pcb"))
print([tool["function"]["name"] for tool in row["tools"]])
print([image.size for image in row["images"]])
print(row["messages"][1]["content"])
```

The lightweight reader supports a single physical subset or `subset=None` for all nine. It decodes arguments into objects. Do not decode them twice. For the aggregate views `practice` or `design`, use `datasets.load_dataset`. A processor expecting interleaved content may need one image block per leading `<image>` placeholder followed by a text block. Keep the same order and remove the placeholders if the processor inserts them itself.

## Three-stage recipe

[The recipe](provenance/curriculum.json) counts candidate examples before token filtering. These are proposed training workloads. No model, training measurements or checkpoints are bundled.

| Stage | Training selection | Rows | Example learning rate |
|---|---|---:|---:|
| Foundation | All practice training rows | 60,016 | 0.0001 |
| Coarse | 104,526 design rows and 26,131 practice rows | 130,657 | 0.00005 |
| Refiner | 16,826 focused design rows and 1,869 practice rows | 18,695 | 0.00002 |

For a sequential adapter run, start foundation from a multimodal instruction model and initialize each later stage with the previous adapter. Reset the optimizer at each transition. Within each later pass sample practice rows without replacement, one for every four coarse design examples or nine refiner examples. Rows can recur across stages. The refiner selects `wire_bend`, `route_bend`, `via_gap`, `route_gap`, `masked_assignment`, `compare_renamed`, `compare_extra_pads`, `compare_unassigned` and `compare_multiple_pcb_nets`.

The example recipe targets Qwen3.5-9B with one pass per stage and a 4,096-token limit. Count tokens after applying the model's chat template and image processor. Log exclusions by task and skip overlong conversations intact. Truncation can separate a tool call from its observation.

## Conservative evaluation

For a next-action task, give the model only the prefix preceding the selected assistant message, together with the tools and images. Evaluate the predicted tool name, argument values, preview flag and grounding in previous observations. Measure final answers separately. Equivalent routes and alternate valid tool sequences may differ from the example. For new projects, confirm actual saved files, pin membership and board geometry independently.

[overlap.csv](provenance/overlap.csv) contains only rows matching earlier partitions. Flags identify exact canonical messages with ordered image digests or any exact PNG match. Validation is compared with training. Test is compared with training and validation. Tool menus, labels and source IDs are excluded from the match key. The following view keeps 18,068 validation rows and 18,586 test rows.

```python
import csv
from pathlib import Path
from datasets import load_dataset

with open("provenance/overlap.csv", encoding="utf-8", newline="") as f:
    blocked = {r["id"] for r in csv.DictReader(f)}

def filtered(split):
    rows = load_dataset(str(Path.cwd()), "all", split=split, streaming=True)
    return (r for r in rows if r["id"] not in blocked)
```

This optional filter changes task frequencies. Report the configuration, snapshot revision, retained count, filter and whether observations were supplied. Keep test examples out of model selection. Assess unseen workflows separately.
