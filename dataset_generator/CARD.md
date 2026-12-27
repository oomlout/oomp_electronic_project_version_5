# OOMP KiCad design exercises

![Example training views and counts](preview/overview.png)

This release contains **{{examples}} static conversations** derived from **{{boards}} KiCad schematic and PCB pairs**. It targets multimodal instruction tuning and KiPilot tool selection. The examples combine real design evidence with programmatically constructed prompts, filtered observations and proposed edits. No live server or LLM is needed during training.

## Contents

| Configuration | Train | Validation | Test |
| --- | ---: | ---: | ---: |
{{counts}}

![Split counts by subset](preview/distribution.png)

The default `all` configuration references the same files as the individual subsets. Load it once, or mix subsets with your own sampling weights. Do not concatenate both choices. Board revisions, upstream repositories and shared source hashes are grouped before splitting. Identical pairs are removed. Similar circuits from independent projects may still overlap.

## Quick start

Install the supplied requirements in a Python 3.12 environment. From this folder, use the following code for local loading.

```python
from datasets import load_dataset
from loader import records

example = next(records(".", "train", "schematic_to_pcb"))
print(example["messages"][1])
data = load_dataset(".", name="all", split="train", streaming=True)
```

The Parquet files contain embedded PNGs. Each row holds an ID, board ID, family, split, subset, task, difficulty, ordered messages, offered tool names, images and private scoring information in `validation_json`. Tool calls use JSON argument strings. The loader restores native argument dictionaries and attaches the selected schemas from [KiPilot](kipilot/tools.json). Match each `<image>` marker in order to an image. Use the model's own chat template and image processor, and supervise assistant turns only. Do not feed the answer key, identifiers, metadata, future observations or future messages to the model. For inference supply the history up to the next assistant turn.

## Construction

The generator checks the OOMP Project MCP caches and their CAD source hashes. Whole sheets are cropped from the saved KiCad PDF. Repair drawings are simplified projections from the surviving wire or copper geometry, with the requested endpoints marked where appropriate. Copper drawings use schematic pad markers and omit zones, arcs, obstacles and manufacturing details. The intact sheet may accompany a PCB repair. Reference values for symbol restoration come from a parts list. A straight or bent wire, segment, assignment or via can be removed from a local representation. Original CAD stays unchanged.

The tool interface is a selection from KiPilot MCP 0.4.0. Tool observations are **synthetic filtered excerpts** projected from saved evidence, not recorded calls to an editor. A prompt can provide schematic terminal evidence directly. KiPilot's own schematic netlist returns item IDs grouped by sheet, so the reference and pin table is never presented as that result. Runtime capabilities depend on the KiCad build, editor and active sheet. Every proposed edit stops at a dry run.

Tasks cover symbol values, net membership, copper layers, route length, wire and track repair, via previews, terminal agreement, injected missing assignments and KiPilot navigation. Difficulty increases from lookup through local restoration to combined repairs. Tasks are capped per design. Frequencies reflect eligible evidence. See [task counts and generator settings](provenance/build.json) and [source manifest](provenance/boards.jsonl).

## Evaluation and limits

Use held-out families. Score exact tool choice, argument validity, terminal membership, units and action ordering. Compare geometry with the original, allowing reversed routes and alternative valid paths. Sum planar length without vertical via distance. Identical terminal sets can have different net names. Assignment agreement does not establish continuity. Source differences may be import conventions. Invalid or unavailable packages should be investigated before building.

These are constrained reconstruction and inspection tasks. Their source designs have no blanket guarantee of electrical correctness, optimal layout, library availability or manufacturability. The dataset checks are offline. They do not execute real edits, ERC or DRC. Test changes in disposable copies with independent KiCad checks and human engineering review before use. The template distribution and simplified visual style may limit transfer to free-form work.

## Rights

This collection includes material derived from multiple upstream projects. See each repository and revision in the source manifest. Review redistribution permissions, attribution and applicable share-alike obligations per source before publishing. No blanket license is granted here. The [KiPilot MCP](https://github.com/belaszalontai/kipilot-mcp) tool descriptions and schemas are adapted from version 0.4.0 under [Apache 2.0](kipilot/LICENSE.txt). The subset and function envelope were selected for this release.
