# Harvesting board patterns and functional blocks

The aim is to answer design questions with traceable examples. For a 3.3 V I²C sensor, find similar boards, compare bus protection and pull-ups, then inspect the original schematic, placement and routing. Keep measured facts, inferred roles, reviewer decisions and unresolved details separate.

## 1. Establish a baseline

Start with the [saved catalogue](survey.csv) and [survey totals](survey.yaml). There are 1,883 boards, 44,610 physical BOM rows, 1,832 schematic netlists and 1,879 outlines. Five boards have full block assignments. Three board pattern examples include one of those five. The other two examples cite source connections only.

Recheck config, original manifests, CAD hashes, netlists and routing reports. Keep 51 missing netlists and four missing outlines in separate repair queues. Two boards appear in both queues. Continue extracting whatever each source supports. Keep 77 untagged boards visible for discovery.

Use a resumable record per project with the project ID, stage, input hashes, extractor version, evidence paths, assignments, unresolved items and next action. Preserve manual corrections. A changed diagram template should redraw diagrams without redoing electrical analysis.

## 2. Calibrate on five additional boards

The [sensor review queue](sensor_harvest_candidates.csv) contains 85 boards with both screening tags, a schematic netlist and at most 35 BOM rows. One is already partitioned. Tags suggest a review opportunity and do not prove a board pattern.

| Proposed board | ID | BOM rows | Review question |
|---|---|---:|---|
| [Adafruit BME680](../../parts/oomp_project_github_adafruit_adafruit_bme680_pcb_adafruit_bme680_current/README.md) | `d42e21` | 15 | Which supply and bus conditioning choices does Adafruit make? |
| [SparkFun BME680](../../parts/oomp_project_github_sparkfun_spark_fun_environmental_sensor_breakout_bme680_qwiic_environmental_bme680_current/README.md) | `a1aca7` | 13 | How does SparkFun implement the same sensor? |
| [SparkFun BMP384](../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_bmp384_breakout_current/README.md) | `0c4fe4` | 11 | What is shared with the Micro version? |
| [SparkFun Micro BMP384](../../parts/oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp384_qwiic_micro_bmp384_breakout_current/README.md) | `fc6419` | 11 | Does the circuit change with the layout? |
| [SparkFun Qwiic BME280](../../parts/oomp_project_github_sparkfun_qwiic_atmospheric_sensor_breakout_bme280_qwiic_atmospheric_sensor_current/README.md) | `655b72` | 13 | Can the existing source example be promoted to a complete partition? |

Use the existing Adafruit accelerometer example as a regression check. Preserve the ADXL345 versus ADXL343 discrepancy and the split resistor array. Review all five new proposals before widening the production allow-list.

## 3. Process each project from source to review

1. Read the authored YAML, manifest and saved CAD. Verify file and source hashes. Reconcile references across schematic, BOM, pads and fitted options. Record ignored graphics and purely mechanical features separately.
2. Propose the board pattern from the main device and actual signal paths. Record function, interfaces, vendor, revision, rail names, connector pin order and optional features. Allow several roles for combination boards. Do not infer an operating voltage from a net name alone.
3. Start at each functional anchor. Follow both ends of every passive, switch and jumper. Trace power, bypass, pull-ups, level translation, address selection, indicators, reset, clock and programming. Record primary and supporting references, values, terminals, shared nets and boundary ports. Assign each electrical terminal once at the leaf level. Parent blocks aggregate their children. Leave ambiguous roles explicitly unresolved.
4. Match against the existing OOMP library. Keep confirmed IDs, candidates and unknowns distinct. Rank missing components by distinct boards affected, reusable patterns unlocked and whether they block interpretation. Keep the electronics checkout read-only.
5. Compare topology, values, terminal mapping and placement separately. Reuse a design ID for placement changes. Retain changed component choices or wiring as related designs with evidence. Record copper layers, vias and trace lengths with units and state whether each measurement covers a net or a specific path. Keep an example distinct from a reviewed ideal.
6. Generate analysis YAML, linked block diagram, component hover details, PCB highlights, schematic crops, comparison views, PDFs and both READMEs. Reuse verified assets. Update the pattern pages, module navigation and MCP search index from accepted records.
7. Verify references and links, both endpoints of drawn connections, shared units, source hashes, category colours and readable diagrams. Rerun unchanged and confirm stable outputs. Stop the affected project on a failed check, save the reason and continue the queue.

## 4. Expand by reusable function

| Wave | Scope | Decision |
|---|---|---|
| A | Five above | Review each board, both paired comparisons and every new design ID. |
| B | 20 additional mixed boards | Include non-I²C and multi-sensor boards as controls. Review every proposed merge and split. Fix recurring mistakes before scaling. |
| C | Remaining eligible sensor candidates | Reuse regulator, connector, indicator and bus blocks. Separate sensor breakouts from boards that happen to contain a sensor. |
| D | MCU breakouts, USB interfaces and power | Begin with the Pro Mini. Distinguish host boards, shields and dedicated programmers. Compare reset, clock, power and programming circuits. |
| E | Remaining catalogue | Work through display, audio, memory, motor, radio, battery and complex boards. Introduce hierarchical diagrams before dense or multisheet designs. Handle source exceptions separately. |

The survey flags 595 linear regulator candidates, 335 microcontroller candidates and 126 USB-to-UART candidates. These counts overlap. Power harvesting runs across every wave. Review the order after measuring the first five.

## 5. Scale safely and measure progress

For a team of ten, use six independent project workers, two cross-board reviewers, one visual and link reviewer, and one integrator. Workers write separate proposals. The integrator alone allocates shared IDs, merges taxonomy changes and rebuilds shared indexes. Run a single worker baseline first and compare throughput, review time and rework before expanding concurrency.

Track source-ready, pattern proposed, partition complete, electrically checked against CAD, visually checked, reviewed and blocked independently. Log project, stage, timestamp, duration, inputs, output paths, decision, reason and reviewer. Record first-run and cached times separately.

Each checkpoint should deliver a coverage table, contact sheets, interactive comparisons, a ranked component backlog, unresolved design questions and estimated remaining time based on measured throughput. Review every new circuit family, contradiction and uncertain merge plus a random sample of repeated designs. Hold the affected family if a sample exposes a systematic error. Hardware verification and approval of an ideal design remain separate decisions.

## 6. Make each harvest easier to repeat

Start Wave A with the [ready-to-paste goal](wave_a_goal.txt). The [board_harvester agent](../../.codex/agents/board-harvester.toml) handles one assignment at a time. Its [field guide](../../boards/functional_blocks/AGENTS.md) and [YAML note template](../../boards/functional_blocks/harvest_note.yaml) are also usable directly. The lead can run roles in sequence when fewer workers are available.

### Keep a record at three levels

| Owner | Location | What to preserve |
|---|---|---|
| Board worker | `harvest/wave_a/<short>/notes.yaml` and `proposal.yaml` alongside this plan | Source fingerprints, exact evidence, decisions, uncertainties, proposed membership, attempts, timings and next action |
| Lead | `harvest/wave_a/README.md` | One row per board with owner, stage, packet link, last check, reviewer, blocking issue, duration and next action. Summarize new IDs, merges, rejected proposals and open problems. |
| Lead after review | [Design notes](../../boards/functional_blocks/NOTES.md), [agent guide](../../boards/functional_blocks/AGENTS.md) and tests | Reusable lessons with a source example, failure symptom, cause, corrected procedure and a way to verify the fix |

Keep timestamps and attempts in the work record so that a cached rerun need not rewrite canonical parts. Preserve superseded decisions and link the correction back to the original. Distinguish generated, independently checked, human reviewed and hardware verified. A reference to a schematic is evidence for a circuit claim, never proof of a physical test.

### Test the instructions as well as the boards

1. Time the Adafruit BME680 baseline. Record every missing instruction, manual intervention and assumption. Update the guide before assigning the next boards.
2. Have the reviewers independently check the BME680 vendor comparison and the BMP384 layout comparison. Document the evidence supporting each decision to split or reuse a design.
3. Give a fresh worker the Qwiic BME280 assignment using only the reusable agent, repository instructions and source files. Record any additional help it needed. Test a restart from its saved packet without repeating work whose evidence is unchanged.
4. At handoff report which instructions improved, which tasks still need judgement, and which recurring tasks should become code or tests. Preserve board-specific exceptions in that board's packet. Include links to the completed notes and remaining questions before moving to another wave.
