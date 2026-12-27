# KiCad with OOMP

**{{count}} static training conversations** combine the original KiCad curriculum and new component, project research and layout exercises. Select `all` for a single copy of each conversation or select a task directory by name.

{{counts}}

## Using the data

Read Parquet with Hugging Face Datasets or the [example reader](loader.py). With a local copy, run this from the repository root.

```python
from loader import records
example = next(records(".", split="train", subset="engineering_workflows"))
print(example["messages"][1]["content"])
```

Supply the ordered tool menu and image inputs. Decode function arguments from JSON once. Keep tool IDs paired with responses and supervise assistant messages, including tool calls. Never insert the scoring field `validation_json`, row ID, task or provenance into the prompt. Measure lengths with your own multimodal processor. Longer workflows may exceed 4,096 tokens.

## Three tool namespaces

- `oomp__` searches catalogue parts, parameters, manufacturer identifiers, pins and KiCad mappings. Recorded usage links help locate existing boards.
- `oomp_project__` inspects saved designs. Routing statistics describe copper geometry. The planar endpoint graph omits planes, vertical distance and some intersections.
- `kipilot__` targets the active KiCad document. Use [dispatch.json](kipilot/dispatch.json) to map the names back to actual server functions. [tools.json](kipilot/tools.json) contains the schemas.

Each row has id, board_id, family, split, subset, task, difficulty, messages, tool_names, images and validation_json. The original 9 subsets retain the source split, images and calls with the KiPilot prefix added. The 6 new subsets use filtered observations from read-only OOMP MCP queries. Some reference tasks link multiple servers. KiPilot contexts for placement and routing describe constructed boards. The proposals teach bounded geometry decisions using observed component pitches or copper styles. No generated edit was executed.

New proposals are previews. Some inherited examples contain authorized saves on disposable projects. Never replay any calls automatically. Independently check constraints, package compatibility, electrical properties, clearance, ERC and DRC. A historical example alone cannot establish a recommended design.

## Evaluation

The original family groups remain intact. New design exercises inherit those splits. Independent-reference exercises exclude the target family and use only another board in the same split. Component lookup tasks group equivalent passive specifications where known. Components may also appear in many design families. Common templates, parts and images can recur. Hold out new components independently to measure unseen-part performance. Evaluate function choice, argument accuracy, uncertainty and valid geometry separately. [Build report](provenance/build.json) lists source counts and coverage exceptions.

[Part sources](provenance/parts.jsonl) · [Board manifest](provenance/boards.jsonl) · [Rights and source index](LICENSE.md) · [File hashes](SHA256SUMS)
