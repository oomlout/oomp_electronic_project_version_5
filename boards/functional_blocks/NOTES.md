# Design decisions from the first five boards

## Boundaries and identity

The catalogue mixes sensors, tools, interposers, full computers and passive mechanical designs. Use a hierarchy for browsing and independent comparison keys for finding relatives across branches. Every library record has an ID assembled from ordered taxonomy fields, an immediate parent, children, a distinct board count and all occurrences. The separate `functional_block_parts` tree keeps circuits out of physical BOMs and the 1,883-project inventory.

| Dimension | Pilot decision |
|---|---|
| Purpose | A broad family such as power supply or communication |
| Topology | A useful class such as linear regulator or dual RC data filter |
| Specification | Nominal output and selected device when supported by the design |
| Designer and family | Upstream owner and named product line, independent of the component manufacturer |
| Era | Null without evidence. Preserve printed version marks and upstream commits separately. Neither proves a launch year. |
| Design index | Source alias backed by the ordered roles, values and local pin-to-net groups |
| Placement | A separate key over relative pad locations, shapes, rotations, size, sides and numbering |
| Occurrence | Full project ID and the local B number. The B numbers are fixed by the authored order. |

For example browse `functional_block / power_supply / linear_regulator / 3_3_volt / ap2112k / sparkfun / serial_basic`, then open spar_14050 to see both layouts in a single design folder. Use the full indexed IDs. Short keys are for comparison within this library. They are not global redirects. The sample is too small to impose chronological era labels. Keep real revisions as provenance and add dated ranges only when a source establishes them.

## What a comparison proves

- The topology key strips reference and net names and retains pin grouping in curated role order. It describes the local subcircuit. Inspect the full port map for external loads, rail identities, enable conditions and unused pins. Unconnected terminals remain separate. Matching keys alone do not establish interchangeable designs.
- Selection compares role values. The two Serial Basic U1 symbols both identify AP2112K. The CH340C BOM gives only 3.3V. That inference is visible in the notes and the normalized role values. Original labels remain in the component map.
- The exact circuit key includes numbered pins. The resistor-symmetric key ignores terminal order only on matched two-terminal resistors. In the XBee data filters R5 swaps pad numbers. A polarity-sensitive component, adjustable resistor or array must keep numbered pins.
- Layout comparison removes translation by anchoring to the first member's mean pad position. Rotation and reflection remain visible. A route-only change does not split the placement key. Compare full track evidence and source PCB hashes for those cases. The drawing includes every routed segment on the selected pad nets, even outside the block, and omits fills. Segments on other nets are faint context.
- Grounded capacitors are assigned according to schematic context and observed position. The XBee 5 V bypass is grouped with the USB bridge. The 10 uF and 100 nF output pair is grouped with the MIC5219. These assignments are interpretations. A shared rail does not establish which load a capacitor serves.
- The nominal physical BOM is 90 rows. Eleven solder links add eleven symbols. ADXL R1 has four units and one physical package. Multiple blocks can share a package without counting it twice. The 35 blocks cover 101 electrical references. Pinless source symbols are retained separately.

## How to use the survey

`survey.csv` has one row per project. The candidate tags use the patterns in the taxonomy YAML against values, symbol names, footprints and accepted IDs. A hit is a search lead. For example a MOSFET marking alone cannot establish a level shifter. A blank tag means no rule matched. Null rules are author-only classes.

The motif scan checks each available netlist independently. Enable tied to input requires IN or VIN, OUT or VOUT, EN, and a GND pin on GND. Both-rail capacitors require a grounded C reference on each of those nets. Parallel capacitors share a non-ground node and GND. The diode pair requires a net whose only two distinct references are a resistor and a D or LED device. Counts overlap and depend on the naming conventions. The 51 projects without netlists have no inferred schematic motifs. One cached sheet has no parent context.

## Changes worth discussing before scale-up

Prioritize related designs by the motif scan, then inspect a diverse set of outliers. Keep portable component roles stable instead of inferring role order from reference numbers. Explore a separate routed-geometry index, split support networks where reused independently, and add hierarchy-aware crops before complex designs. Track physical review separately from generated verification. Keep the next batch gated on the five-board review.

## Decisions after review

Keep the library in this repository. Work function first, beginning with power supplies. Review reusable KiCad schematic and placement fragments as a separate next step. Stable technical keys remain available in the index, with readable source names for navigation. A matched resistor reversal is retained as an exact circuit variant within a common design. Layout changes alone do not create a new part. The module tree includes a real descendant preview and a distinct, optional ideal. Compare neighbouring implementations before proposing an ideal. Pinouts and individual LED networks are reusable nested roles.

## Board patterns

Use `board_pattern` for a reusable arrangement of functional blocks at board scale. Use the existing `functional_block` IDs for the circuits that fill its roles. A board is an example of a pattern. Several boards can implement the same pattern with different circuits or placements.

Initial branches in [board_patterns.yaml](../../config/functional_blocks/board_patterns.yaml)

- `board_pattern_mcu_breakout`
- `board_pattern_sensor_breakout`
  - `board_pattern_sensor_breakout_i2c`
    - `board_pattern_sensor_breakout_i2c_sparkfun`
    - `board_pattern_sensor_breakout_i2c_adafruit`

The I²C pattern needs a sensor and bus access. Record supply conditioning, level shifting, pull-ups, address selection and indicators where present. Link to concrete module IDs and board evidence. Keep the interface searchable across functions. Add a vendor specialization only when examples demonstrate a repeated design choice. Qwiic and STEMMA QT are connector roles and can occur across vendors. Keep example layouts together and leave the reviewed ideal unset until design review.

The board pattern pages cite specific schematic connections. The five original pilots and the five Wave A sensors have full block assignments. A source example does not imply that every component has been assigned.

## Wave A decisions

The Adafruit BME680 reuses the ADXL board’s level shifter and regulator. The SparkFun BME680 and BME280 reuse the bus, pull-up and LED circuits after comparing numbered terminals and normalizing header and jumper labels. Keep the BME680 copper conversion warning on that layout. The Micro BMP384 ties chip select to VDD. The standard board exposes it. They share three other circuits with different pads and component packages.

The original BOM remains authoritative for confirmed matches. The Wave A analysis adds four candidate connectors by comparing the JST footprint, pad numbers, sizes and distances. Pad corner shapes differ. Keep these as candidates. Neither net membership nor a schematic default proves copper continuity. See the [independent review](../../report/functional_blocks/harvest/wave_a/electrical_review.md) for exceptions.
