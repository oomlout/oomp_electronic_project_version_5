# Terra guide for decomposing a circuit

Read the repository AGENTS.md, README_AI.md, mcp_server/AI.md, these [design decisions](NOTES.md) and the [commands](README.md). The original regression set is dac161, d44969, ab2406, cd881f and 6afc22. The local build also includes the five approved sensor boards in [wave_a.yaml](../../config/functional_blocks/wave_a.yaml). Keep both sets fixed until a new wave is approved. In that case use the named scope and preserve the regression set. Queue membership alone never starts another wave.

## One board per assignment

The lead assigns a wave name, short ID, full project ID, review question and output directory to the [board_harvester](../../.codex/agents/board-harvester.toml). Use the [harvest plan](../../report/functional_blocks/harvest_plan.md) for the scope and review process. Use `wave_a` for the first expansion. Workers prepare proposals. Only the lead integrates accepted changes, allocates new IDs, updates shared instructions and runs the publication checks below.

1. Create `report/functional_blocks/harvest/<wave>/<short>/` and copy the [note template](harvest_note.yaml) to `notes.yaml` only if absent. Keep the membership packet in `proposal.yaml` keyed by the short ID. Do not edit shared pilot files from a worker.
2. At each stage save the input fingerprints, exact command or inspection performed, outcome, elapsed seconds and next safe action. Use separate entries for failed attempts, retries and cached reruns. Record actual observations and checks. Never invent an elapsed time or silently replace an earlier decision.
3. Give each observation a stable key. For a proposed module cite the schematic file, sheet, references, units, pins, nets and corresponding PCB pads or layers. Record uncertainty and the consequence of a wrong assignment. For example, a shared bus alone does not establish which device supplies pull-ups. Check both resistor terminals.
4. Compare with an existing design. Record what remained equivalent, what changed, and whether differences affect the circuit, layout, or both. Explicitly list missing component matches, unassigned pins and potential conflicts with earlier assignments.
5. On restart read the packet and check fingerprints and outputs against disk. Reopen only dependent stages if inputs changed. Append the reason for invalidation. If blocked, record the exact failure, checks attempted and next evidence needed, then return the packet to the lead.
6. Hand off file paths, checks, timing, outstanding questions and any proposed change to the guide. An independent reviewer traces the relevant connections from source and records agreement or corrections. Never self-approve a design, infer physical testing or publish an ideal.

## Before assigning a reference

1. Resolve the full project ID with the local catalogue. Check the title, revision and short ID. Read the entire authored part of `config/part_details/<id>/working.yaml`, the generated CAD section, the original manifest and warnings. Verify source files against their recorded hashes. Stop on a stale cache, a missing sheet or an ambiguous match. Never modify source CAD or the electronics dependency.
2. Open the saved schematic PDF and netlist under `oomp_normalized/mcp_assets/schematic`. Check sheet scope and units. Compare symbols and pins with `presentation/bom.csv` and the screw, jumper and non-electrical features omitted from purchasing. Resolve supply, return, logic and control nets by pin assignment. Leave voltage, direction, assembly options and manufacturer suffixes unknown when evidence is missing.
3. Read connector and critical IC connections at both ends. Watch for generated unconnected nets, stale symbol names, reused CAD libraries and nets renamed by KiCad. Check the PCB pad by reference and number, then inspect the layer plots. A net assignment alone cannot prove continuity. Do not infer circuit safety, voltage compatibility or a fabrication recommendation.

## Wave A checks learned on the Adafruit BME680

Use the repository virtual environment. Call `source(board)` from `boards.functional_blocks.analysis.working` to obtain base, CAD, signals, pads, parts, ignored symbols and provenance. Then call `audit(parts, pads, signals)` from `boards.functional_blocks.evidence.working`. A pin with a pad can still be on the wrong net. This check compares complete terminal sets, handles renamed PCB nets and reports isolated pads separately. Verify the original Eagle contactrefs too. Expand every space-separated pad in an Eagle device connection before comparing counts. On the baseline one GND symbol pin connects to pads 1 and 7. Inspect the two copper faces and confirm which signals have routed segments or vias. Record the distinction between total routed length and an endpoint path.

Count the physical BOM and the schematic membership separately. Include jumpers and test points even if absent from the purchasing BOM. Keep null mounting pins, generated unconnected pins and PCB-only NC pads explicit. Never assume a jumper is assembled closed from its name. Cite the source if describing intended defaults. Distinguish schematic grouping from a bypass role inferred from placement.

For the four SparkFun reviews aim for six comparable slots where supported. Use bus connectors, sensor with bypass, address and mode, bus pull-ups, power indicator, and auxiliary contacts in that order. Prefer D, R, then any jumper for indicator roles. Keep reference order consistent across the BMP384 pair. Use short card headings and descriptions (about 16 and 22 characters), plus single-sentence notes and checks under 115 characters. The six-slot grid allows horizontal neighbours within each row of three and vertical neighbours three apart. Only draw verified shared nets. Retain all other ports in the record. Validate the keyed packet with `analyze(board, spec)` before returning it.

Use UTC wall-clock time from start to handoff, record stage timings separately, and capture the exact hashes from the input files. Include the help or manual intervention required. On the final BME280 exercise, reopen the saved packet, recheck fingerprints, and report which steps were reused.

## Checks added after the fresh-worker exercise

- Expand Eagle device connections to every physical pad, including repeated ground pads. Inspect signals with no contactrefs separately. The BME280 file contains an empty N$1. Exclude empty groups from electrical counts while retaining the observation.
- Record explicit reference aliases such as ADDR to ADDR0 in `reference_aliases`. Verify inverted net names by endpoint, including !CSB! and `~{CSB}`. Do not guess from punctuation.
- Check the actual jumper polygons, source stroke width and converted pad boundaries. Record gaps, missing fills and conflicts with silkscreen or tables. Keep nominal circuit reuse separate from assembled continuity. Check drills and contact positions before treating a match as proof of fit.
- Compare ordered pin groups, values and intended roles. Keep package and tolerance changes with the source-specific layout. A signal tied high on one board and exposed on another changes the circuit. Use the library record's source_selection to inspect original footprints.
- Use sheet_windows_mm when labels or tables extend beyond a crop. Check the enlarged view, comparison scale, printed links and pad label positions. Leave original schematic lettering intact and record source overlaps.
- Save packet timings, exact commands and input hashes before the first handoff. Test reopening the packet without the previous conversation. Record which files changed and what work was skipped.

## Author a small membership packet

Use the shape in `config/functional_blocks/pilots.yaml`. Each node has a slash-delimited taxonomy path, concise label, space-separated references in stable role order, short explanation and optional normalized role values. The first reference is the anchor. Example for the SparkFun regulator:

```yaml
- [power_supply/linear_regulator/3_3_volt/ap2112k, AP2112K, U1 C1 C2, 1 uF on each rail, [AP2112K-3.3, 1uF, 1uF]]
```

1. Find the matching parent in `functional_block_parts/index.yaml`. Reuse the function, topology, specification, vendor and family names. Select one anchor, then add supporting circuitry in equivalent role order. Use explicit normalized values only when the original value or symbol supports them. Preserve the unmodified component records. Write unresolved discrepancies to the board review field.
2. Trace each passive. Follow both terminals of every LED resistor, bypass capacitor, crystal load, protection part and jumper. Assign each electrical pin exactly once. A component may occur in multiple blocks only through disjoint units. The pilot assigns R1 unit A to the LED and B, C, D to the mode circuitry. List frames, fiducials and graphics separately. Do not turn them into purchased parts.
3. The edge tuple is the zero-based node pair, a display label and one or more exact schematic net strings. Quote special characters. Draw only high-value connections. The analyzer exports every shared net, including ground. No signal arrows unless direction has been checked independently.
4. Use the pilot grid only for the existing six or eight nodes, or the seven-node clock layout. Keep related circuits in the same slots. Keep horizontal and vertical links between neighbouring blocks. A larger design needs a new layout and sheet plan. The current detail renderer assumes one sheet, a supported outline and quarter-turn pads. Do not apply it blindly to hierarchical, angled or isolated designs.
5. If another project is approved, first prepare a separate proposal outside the generated folders. Parameterize the pilot allow-list, comparison groups, renderer, fixtures and contact sheet labels together. Resolve any ID collision by comparing the complete roles and terminal memberships. Never change public project IDs or infer a design date from a checkout or file timestamp.

## Acceptance

Run the build, check and tests from README.md. Inspect each diagram and every detail PDF page. Compare the correct schematic excerpt with the highlighted pads, active nets and both copper faces. Confirm that labelled links exist at both ends, the shared scale is unchanged within each pair, and legends, references and notes are legible. Report uncertainties and links alongside counts. Re-run without changes and confirm drawing reuse. Respect concurrent atlas work. Do not touch shared launchers, re-import projects, commit or push.

## Frozen catalogue assignments

Read the frozen row and verify its full ID with `boards.functional_blocks.catalogue.ledger.working.inventory()`. Keep the queue unchanged. One worker writes only `report/functional_blocks/harvest/wave_<letter>/<short>/notes.yaml` and `proposal.yaml`. Use the B01 packets as examples. The six-slot constraint above belongs to Wave A only. Use the required number of blocks, retain the evidence for every sheet, and allow a single example.

For native KiCad and Eagle, run the following in the repository environment with the assigned short ID.

```python
from boards.functional_blocks.catalogue.ledger.working import HERE, inventory, read
from boards.functional_blocks.catalogue.intake.working import inspect, collect
from boards.functional_blocks.catalogue.partition.working import partition
row = next(r for r in inventory()[0] if r["short"] == short)
decision = read(HERE/"decisions.yaml").get(short, {})
source = inspect(row)
evidence, routing, issues = collect(row, source, decision, {})
# After saving the packet, validate its exact block and nested membership.
result = partition(row, source, decision)
```

* Resolve renamed references by schematic path UUID and full physical terminal group. Native no-connect labels can differ. Check each isolated pad has no other terminal or routed segment. Preserve duplicate pad instances and flag coincident unplated holes.
* Compare sibling source bytes before assuming two branded interfaces differ. Check measured pitch, capacitor case, switch sections and symbol values against BOM matches. A conflicting match is a candidate. Strip project-library prefixes before classifying a device.
* For a shared package intersect block and child unit filters. Give shared jumper centres their own leaf. Enumerate chip selects, feedback taps, unassigned contacts and bus returns. A PGOOD tap distinguishes an indicator from a simple LED branch. Confirm every proposed reuse against boundary functions and ordered pins, even if hashes agree.
* For visual review compare rotated pads against the raw PCB and inspect the largest symbol on each sheet. Check both hover and keyboard selection, singleton behaviour, hierarchy links, unresolved labels and schematic clipping. Record sample IDs and actual observation. Keep original project markings visible when a component identity is corrected.
* For partial evidence record the exact missing scope, source discrepancies and a safe recovery step. Blank references and empty purchasing tables are insufficient evidence of artwork. Distinguish unassigned track geometry from an empty board. Never transplant a boundary across IDs.

## Publishing after the pilot

Keep the five full board partitions separate from optional read-only excerpts. Resolve explicit board aliases in design_numbers.yaml. Keep reversed matched resistor terminals in the same design with distinct circuit evidence. Never publish a separate part for a placement change. Retain the full project ID and nested LED and connector roles. Select a descendant in representatives.yaml only when its circuit actually belongs to that branch. Never promote an example to ideal without explicit review. Test the Pages bundle, offline HTML and the links from the illustrated module tree before handoff. See README.md for the browser review command.
