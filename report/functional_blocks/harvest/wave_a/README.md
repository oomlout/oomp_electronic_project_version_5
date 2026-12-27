# Wave A · five sensor breakouts

[Browse the boards](../../index.html#d42e21) · [Board diagrams](../../wave_a.pdf) · [Interactive views](../../interactive_wave_a.pdf) · [Comparison views](../../interactive_wave_pairs.pdf) · [Machine-readable coverage](coverage.yaml)

[![Five sensor boards](../../wave_a.png)](../../wave_a.pdf)

Each board has six checked blocks. Across 30 occurrences, 22 designs are new and eight reuse a design with another layout. Including the original five pilots, the library contains 52 designs and 63 layouts across 65 occurrences. The 227 part folders also include taxonomy parents. There are no unused module or layout records in this build.

## Coverage and worker time

Each ID opens the worker's resumable record. Each name opens its six detail panels. Times are elapsed seconds for evidence, proposal, checks and handoff. Workers overlapped. Rendering, review and packaging are separate.

| Board | Packet | Worker | Seconds | BOM matches | Candidates | Pins | Nets | New / reused |
|---|---|---|---:|---:|---:|---:|---:|---:|
| [Adafruit BME680](../../d42e21.pdf) | [d42e21](d42e21/notes.yaml) | Baseline | 247.5 | 14/15 | 0 | 64 | 11 | 4 / 2 |
| [SparkFun BME680](../../a1aca7.pdf) | [a1aca7](a1aca7/notes.yaml) | BME680 | 267.8 | 10/13 | 2 | 49 | 10 | 6 / 0 |
| [SparkFun BMP384](../../0c4fe4.pdf) | [0c4fe4](0c4fe4/notes.yaml) | Standard | 256.0 | 10/11 | 0 | 47 | 13 | 6 / 0 |
| [SparkFun Micro BMP384](../../fc6419.pdf) | [fc6419](fc6419/notes.yaml) | Micro | 245.2 | 10/11 | 0 | 42 | 12 | 3 / 3 |
| [SparkFun Qwiic BME280](../../655b72.pdf) | [655b72](655b72/notes.yaml) | Fresh worker | 234.2 | 10/13 | 2 | 48 | 12 | 3 / 3 |

The 81 electrical references include 63 purchasing rows and 18 other references, including jumpers and test points. The CAD check covered 250 schematic pins, 245 netted pins, 284 pad positions and 31 diagram links. Four floating mounting terminals and one unconnected regulator pin account for the difference in pin counts. The remaining PCB-only pads are recorded separately.

## Decisions to inspect

- [BME680 across vendors](../../index.html#d42e21/B3/vs/a1aca7/B2). Adafruit regulates VCC to 3.3 V and translates the two bus lines with 10 kΩ pull-ups on each side. SparkFun shares the sensor's 3.3 V rail with both sockets and connects two 4.7 kΩ resistors through I2CPU0. The Adafruit level shifter and AP2112K supply reuse designs from 6afc22.
- [BMP384 chip select](../../index.html#0c4fe4/B2/vs/fc6419/B2). Standard U1.6 reaches J3.6. Micro U1.6 is tied to VDD. The SPI text on the Micro sheet cannot establish external chip-select access. Check the fit of the two single contacts against the 0.7 mm drills.
- [BMP384 pull-ups](../../index.html#0c4fe4/B4/vs/fc6419/B4). The pair shares its address, pull-up and LED circuits. The layouts preserve the change from 0603 to 0402 parts. Do not substitute BOMs across the boards.
- [SparkFun BME680 and BME280](../../index.html#a1aca7/B4/vs/655b72/B4). Pin membership and normalized nominal roles support shared connector, pull-up and LED modules. Layouts retain the distinct references, pad geometry and original values. On the BME680, converted I2CPU0 and PWRLED0 copper polygons have nominal **0.00635 mm gaps** at pad edges. Check the original trace outlines and actual fitted links. On the BME280, check conflicting SJ and JP names against the numbered terminals.

## Component priorities

[Ranked YAML with source references](missing_components.yaml). The source BOM reports 54 matches out of 63 rows (85.7%). The derived analysis identifies four connector candidates without changing the BOM or electronics checkout.

1. Review the existing JST SH four-pin right-angle part against J5/J7 and J1/J2 on the two SparkFun BME boards. The footprint names, dimensions and pad distances agree. Rectangular and rounded pad corners differ. Confirm the connector before promoting any match.
2. Add BME680 and BMP384 records. Each would cover two boards. Check precise part numbers, footprint and pin mapping.
3. Add BME280 for the final sensor. Keep the three sensor identities separate.

## Reproducibility and limits

[Electrical review](electrical_review.md) · [Visual review](visual_review.md) · [Review fingerprints](reviewed_inputs.yaml) · [Search index](../../block_search.json) · [Build guide](../../../../boards/functional_blocks/README.md)

All five packets passed the independent CAD and visual reviews. The worker packets remain proposals, so the reviewed integration is recorded separately in [wave_a.yaml](../../../../config/functional_blocks/wave_a.yaml). Original CAD and the upstream component library were left unchanged. The diagrams use source excerpts. Two BME280 labels overlap in the source and widely separated symbols benefit from zoom. Saved zone fills are absent. Trace lengths sum board-wide routed segments per net, excluding fills and via barrels. No hardware, continuity or ideal design has been approved.

## Agent improvements

The baseline exposed a multi-pad GND mapping and differently named schematic and PCB nets. The [agent guide](../../../../boards/functional_blocks/AGENTS.md) now covers those checks, reference aliases, empty Eagle signals, jumper polygons, contact drills, nested bus pinouts and independent crop inspection. The fresh BME280 worker required no coaching. Reopening the packet verified 34 unchanged fingerprints in 0.26 seconds excluding startup. Keep the original observations when an interpretation changes.

## Validation and timing

The run started at 19:49 UTC on 26 December 2026. The lead used five individual board assignments plus independent electrical and visual reviewers, with at most three concurrent workers. The assignment timers include the individual source checks. Shared generation and test times below are wall-clock samples on this checkout. Some checks overlapped.

| Shared operation | Seconds | Result |
|---|---:|---|
| First integrated build | 108.7 | Five sensor packets and five pilots. One provisional design was consolidated after comparison. |
| Final render and local build | 131.7 | 227 records, ten projects and 63 interactive pages |
| Read-only build check | 65.6 | Published records, hashes and generated pages agree |
| Unchanged build | 83.9 | Skipped drawings, rechecked source data and rebuilt the other publication outputs |
| Regression suite | 25.3 | 12 tests passed |
| Edge review | 121.2 | All 65 block entries, routing details on sensor pages, component hovers, comparison and mobile checks |

The local Pages rehearsal opened all 52 design pages and ten project pages. The staged site contained 1,495 files totalling 949,126,947 bytes after compressing 124 legacy explorers in the publication copy. Their decoded bytes were unchanged. GitHub destinations were checked against local files, without a live deployment. The new MCP tool was registered and queried in a separate process. Restart a previously running server to pick it up.

## Proposed Wave B

Hold for review. After acceptance, select 20 mixed designs, including non-I²C controls, multi-sensor boards and boards with different jumper conventions. Review every new merge and split. Prioritize checking converted copper bridges and avoiding duplicate embedded schematic data in hosted pages before expanding the catalogue. The five workers averaged 250 seconds of elapsed time per board, roughly 83 worker-minutes for 20 similarly simple boards before independent review and publication. Treat that as a planning estimate for similar boards only.
