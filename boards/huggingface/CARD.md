# OOMP KiCad Design

**131,062 conversations · 72,795 image inputs · 910 schematic and PCB pairs**

A resistor and an LED share a connection. Its name changes between the schematic and the board, and a piece of copper is missing. Can an assistant inspect the right pads, resolve the board net, and preview a repair?

![Schematic and board views from the same training example](preview/overview.png)

This dataset teaches assistants to inspect electronic designs and propose KiCad actions through [KiPilot MCP](https://github.com/belaszalontai/kipilot-mcp). It combines real design evidence with programmatically generated questions, filtered tool observations and reference answers. The data is static. Training requires no live editor, MCP server or external model.

## Start with one conversation

Install `datasets` and `Pillow`. The examples below work from a downloaded dataset directory. To stream from the Hub, set `source` to the repository ID shown on the dataset page.

```python
from pathlib import Path
from datasets import load_dataset

source = str(Path.cwd())
rows = load_dataset(source, name="schematic_to_pcb", split="train", streaming=True)
example = next(row for row in rows if row["id"] == "8fa960a0897199ad7d7fdb48")
print(example["messages"][1]["content"])
print(example["messages"][-1]["tool_calls"][0]["function"])
print([image.size for image in example["images"]])
```

### Worked example • an LED connection

The image pair above comes from a [SparkFun Qwiic spectral sensor](https://github.com/sparkfun/Qwiic_Spectral_Sensor_AS7265x). The schematic shows R2 in series with D4. The task requests a straight, 0.2032 mm front-layer trace starting at R2 pad 1.

| Step | What the assistant learns |
|---|---|
| Read the prompt | Schematic net `Net-(D4-PadA)` contains D4 pad A and R2 pad 1. |
| Call `kicad_get_pads` for each reference | Both pads belong to PCB net `N$7`. The results provide the pad centres. |
| Call `kicad_get_items_by_net` | Inspect the surviving copper on `N$7`. |
| Call `kicad_create_track_segments` | Preview a 2.083 mm segment between the two pads. |

The decoded final function arguments are shown below.

```json
{
  "dry_run": true,
  "layer": "F.Cu",
  "net_name": "N$7",
  "points": [
    {"x_mm": 198.1445, "y_mm": 138.341099},
    {"x_mm": 200.2275, "y_mm": 138.341099}
  ],
  "width_mm": 0.2032
}
```

Inspect the [full example](examples/route_gap.json), [offered tools](examples/route_gap_tools.json), [schematic crop](preview/schematic.png) and [copper drawing](preview/copper.png). The example JSON links to PNGs for readability. Parquet rows embed their PNG bytes.

## Choose a training subset

The default `all` configuration reads all seven subsets. It references the same Parquet files. Loading both `all` and the individual subsets into a mixture would count rows twice.

{{table}}

![Absolute counts by subset and split](preview/distribution.png)

- **Schematic understanding** covers component values and which pins share a signal.
- **Schematic reconstruction** restores a missing value from a parts list or draws a straight or bent wire between endpoints.
- **PCB understanding** measures planar track length, counts vias and reads a highlighted copper layer.
- **PCB reconstruction** previews a missing track or through via from surviving geometry.
- **Schematic to PCB** matches terminals across representations and previews routes, including renamed nets.
- **Design review** distinguishes assignment differences and locates deliberately removed pad assignments.
- **KiPilot workflows** practices selecting a specific inspection, library or navigation tool.

There are **{{images0}} text-only**, **{{images1}} single-image** and **{{images2}} two-image** conversations. Image counts include reuse. The release contains {{unique_pngs}} distinct PNG byte sequences. See the [task counts](provenance/task_counts.csv) and [full statistics](provenance/statistics.json) for difficulty, dialogue length, image and tool distributions.

## Use it for supervised fine-tuning

Each row holds a complete ordered dialogue, optional images and a menu of KiPilot tools. Tool results are synthetic excerpts derived from OOMP design evidence. The model should learn KiPilot calls only. Supply tool definitions from [tools.json](kipilot/tools.json) in the order of `tool_names`. The catalog includes alternative choices as well as target tools.

For local Parquet training, [the reference reader](examples/loader.py) returns messages, decoded images and the selected tools. It decodes tool arguments into dictionaries. Adapt these to your model's multimodal chat template.

```python
from examples.loader import records

item = next(records(".", split="train", subset="pcb_reconstruction"))
print(item.keys())
```

1. Pair `<image>` placeholders with PNGs in order. Keep tool calls paired with their observations.
2. Supervise only assistant output tokens, including function arguments. Mask system instructions, prompts, image tokens, tool responses and padding.
3. Keep `validation_json` and provenance out of model input. The scoring field is public and can contain the removed geometry.
4. For next-turn evaluation, stop immediately before the assistant response being evaluated. A later observation can reveal the answer.
5. Use validation for development. Reserve the test split for a final check.

See the [schema and evaluation guide](DATA_FORMAT.md) for details, examples of scoring and the optional focused training pass.

## How the release was made

The source collection contained 967 board records. Of these, 37 lacked schematic packages and 20 repeated an existing source pair. The remaining 910 pairs come from 712 upstream repositories. One pair contains an isolated sheet with unknown parent connections.

The generator grouped shared repositories and matching PCB or schematic hashes transitively into 709 families before sampling. Training contains 728 pairs, validation 91 and test 91. Each family stays in one split. Repeated templates and similar circuits remain possible. Across splits, {{shared_pngs}} distinct PNG byte sequences recur and {{cross_split_dialogues_with_images}} distinct exact message-and-image combinations recur when tool menus and metadata are ignored. These counts measure exact overlap only.

For stricter evaluation, [overlap.csv](provenance/overlap.csv) flags 2,670 validation records and 2,208 test records with repeated inputs or complete conversations. The [filtering example](DATA_FORMAT.md#optional-overlap-filter) leaves 10,570 validation and 11,088 test conversations. The published splits retain every row.

The generator reads the OOMP Project MCP's saved KiCad evidence. It crops genuine sheet PDFs and draws simplified views of surviving wires or copper. It omits selected elements from the task representation while retaining the original design as a reference. No source file is modified. [Source details, exclusions and limitations](SOURCES.md) document the process.

## Scope and limitations

A matching terminal set establishes an assignment, not a continuity check. The source route is one possible answer. A model can produce a valid alternative that differs from it. Prompt templates sometimes supply geometry or values deliberately, and some images are supplementary. The drawings omit parts of the physical design. These exercises do not establish independent circuit-design ability or production readiness.

No proposed change was executed in a live editor as part of dataset construction. All edit targets request a dry run. Evaluate tool capabilities, units, clearance, connectivity and electrical constraints independently in a disposable project before applying any suggestion. No benchmark or human approval is implied.

## Attribution and integrity

Source designs come from the [OOMP electronic project collection](https://github.com/oomlout/oomp_electronic_project_version_5) and the upstream authors in [the repository index](provenance/sources.csv). See the [rights notice](LICENSE.md) before redistributing or reusing material. The KiPilot schema snapshot includes its [Apache 2.0 license](kipilot/LICENSE.txt).

The [checksum manifest](SHA256SUMS) covers the release files except itself. Run `python examples/verify_release.py` from a full download. When citing this dataset, include its Hub repository ID, pinned revision, subset and split, and the relevant board IDs for individual examples.
