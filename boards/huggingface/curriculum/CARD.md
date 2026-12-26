# OOMP KiCad Curriculum

**206,078 conversations · 48 tasks · 80,298 image inputs · 30 KiPilot tool definitions**

Train an assistant to start a KiCad project, read a schematic, inspect PCB geometry and propose a change using KiPilot MCP. The dataset pairs short exercises with multi-step tool conversations. It includes calls, observations and assistant targets in static Parquet files. Loading the data requires no KiCad installation, MCP server or model.

[Quick start](#quick-start) · [Field reference](DATA_FORMAT.md) · [Source index](provenance/sources.csv) · [Rights and credits](LICENSE.md) · [Integrity manifest](SHA256SUMS)

## Two examples from training

### Start with an empty project

The [blank-project conversation](examples/from_zero.json) begins with permission to create a schematic and a blank board. The assistant creates both documents, looks up symbols, places them, reuses returned item IDs, adds wiring and labels, checks the net names and saves both files.

![Real KiCad schematic export of the verified two-resistor divider, with VIN, OUT and RETURN](preview/divider.png)

The image above belongs to the [recorded divider exercise](examples/divider.json). Its independent netlist export found `R1.2` and `R2.1` on `OUT`. The [other recorded circuits](provenance/recordings.json) include a [low-pass filter](preview/lowpass.png) and a [high-pass filter](preview/highpass.png).

### Find the board net before proposing copper

![Design subset example from the SparkFun AS7265x board. The schematic shows D4 and R2, and the copper drawing hides the segment between their pads.](preview/overview.png)

In this [SparkFun AS7265x](https://github.com/sparkfun/Qwiic_Spectral_Sensor_AS7265x) exercise, the schematic calls the connection `Net-(D4-PadA)`. The assistant reads both PCB pads and discovers that the board calls it `N$7`. After inspecting the remaining copper, it proposes this argument object for `kicad_create_track_segments`.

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

[Read the whole conversation](examples/route_gap.json) or inspect its [tool menu](examples/route_gap_tools.json), [sheet crop](preview/schematic.png) and [copper view](preview/copper.png). The counts in this illustration cover the design collection only.

## Quick start

After downloading the repository, run this in its root with Python and the `datasets` package installed. To stream from the Hub, replace `str(Path.cwd())` with the published dataset ID and pin a commit with `revision=` for reproducible work.

```python
import json
from pathlib import Path
from datasets import load_dataset

data = load_dataset(str(Path.cwd()), "starter_workflows", split="train", streaming=True)
row = next(iter(data))
print(row["messages"][1]["content"])
for turn in row["messages"]:
    for call in turn.get("tool_calls") or []:
        fn = call["function"]
        print(fn["name"], json.loads(fn["arguments"]))
```

The [local reader](examples/loader.py) pairs each conversation with its selected tool definitions, parses arguments and decodes images. The [format guide](DATA_FORMAT.md) includes multimodal and evaluation examples.

## Choose the data

The default `all` view includes each row once. `practice` combines the first two configurations below. `design` combines the other seven. These are alternative views over the same files. Combining `all` with a narrower view duplicates records.

{{table}}

![Conversation counts by configuration, with practice exercises in green and exercises derived from designs in blue](preview/coverage.png)

- **Practice** contains 75,000 parameterized examples, five recorded tool excerpts, three questions about exported sheets and eight authored questions. Three circuit topologies recur across 3,750 generated projects. Only the seed exercises ran in KiCad.
- **Design** contains 131,062 reconstructions from 910 schematic and PCB pairs across 712 repositories. Exercises cover component values, wire repairs, route gaps, vias, net mapping and design review. Tool observations are reconstructed from saved CAD and cached exports.
- **Images** appear in {{images1}} single-image and {{images2}} two-image conversations. Another {{images0}} conversations contain text and structured messages only. The release contains {{unique}} distinct PNG byte sequences. The image input count includes reuse.
- **Tools** appear in {{calls}} assistant calls. The [tool bank](kipilot/tools.json) contains KiPilot 0.4.0 functions, including distractors. OOMP supplies source evidence. The model-facing actions use KiPilot exclusively.

[Task counts](provenance/task_counts.csv) · [Tool frequencies](provenance/tools.csv) · [Full statistics](provenance/statistics.json) · [Construction and provenance](SOURCES.md)

## Training and evaluation

Use the model's native multimodal tool template. Preserve image order and call IDs. For supervised fine-tuning, train on assistant turns including intermediate calls. Mask the system, user, tool observations and image inputs. Exclude `validation_json`, task labels and source IDs from prompts. The [three-stage recipe](DATA_FORMAT.md#three-stage-recipe) is one suggested use of the existing training split.

**Split leakage matters.** Practice scenarios stay together, and design families are grouped by shared repositories or matching source hashes. Common templates, symbols and local geometry can still recur. Across splits, {{duplicates}} distinct message-and-image combinations and {{shared}} distinct PNGs repeat. [The overlap index](provenance/overlap.csv) flags {{val}} validation rows and {{test}} test rows with an earlier exact match. Use the [filtering example](DATA_FORMAT.md#conservative-evaluation) for a stricter comparison. Even filtered examples may resemble training circuits.

Recorded and simulated calls are examples. Some approved practice tasks contain `dry_run=false` and save operations. Never execute dataset messages automatically. Require explicit authorization, verify the intended project and independently check any generated edits. The examples do not establish electrical safety, manufacturability, design-rule compliance or autonomous agent performance.

## Attribution

Credit OOMP KiCad Curriculum, the relevant [source project authors](provenance/sources.csv) and [KiPilot MCP](https://github.com/belaszalontai/kipilot-mcp). The publisher identifies the design material as CC BY-SA. The bundled KiPilot definitions carry Apache-2.0 terms. See [rights and credits](LICENSE.md) for scope and version information. When citing this release, include the dataset ID, Hub commit, configuration, split and example ID.
