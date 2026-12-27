# Hardware/SparkFun_ACS723_Current_Sensor_Breakout

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **5 of 8 eligible references (62.5%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 19 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J2 | M01-SMTSO-256-ET | SMTSO-256-ET | No supported OOMP component family could be inferred. |
| J4 | M01-SMTSO-256-ET | SMTSO-256-ET | No supported OOMP component family could be inferred. |
| U1 | ACS723 | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Current_Sensor_Breakout-ACS723)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_current_sensor_breakout_acs723_spark_fun_acs723_current_sensor_breakout_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor_breakout](../../navigation/board_pattern/sensor_breakout/README.md) / [sparkfun](../../navigation/board_pattern/sensor_breakout/sparkfun/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="440" alt="Spark Fun ACS723 Current Sensor Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Sensor](#sensor-blocks) | [Configuration](#configuration-blocks) | [Connector](#connector-blocks)

### Sensor blocks

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs723](../../navigation/functional_block/sensor/current/acs723/README.md) / [sparkfun](../../navigation/functional_block/sensor/current/acs723/sparkfun/README.md) / [spar_9228d8](../../navigation/functional_block/sensor/current/acs723/sparkfun/spar_9228d8/README.md) | U1 ACS723 (unmatched) · [C2 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

### Configuration blocks

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Bandwidth](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [sparkfun](../../navigation/functional_block/configuration/mode/sparkfun/README.md) / [spar_e9043f](../../navigation/functional_block/configuration/mode/sparkfun/spar_e9043f/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) · [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

### Connector blocks

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_9228d8](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_9228d8/README.md) | J2 M01-SMTSO-256-ET (unmatched) |
| [B4 · Electrical standoff](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [sparkfun](../../navigation/functional_block/connector/electrical_standoff/sparkfun/README.md) / [spar_9228d8_b4](../../navigation/functional_block/connector/electrical_standoff/sparkfun/spar_9228d8_b4/README.md) | J4 M01-SMTSO-256-ET (unmatched) |
| [B5 · Current sensor output](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9228d8](../../navigation/functional_block/connector/header/sparkfun/spar_9228d8/README.md) | [J1 455-1750-1-ND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |
| [B6 · Current path](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [sparkfun](../../navigation/functional_block/connector/header/sparkfun/README.md) / [spar_9228d8_b6](../../navigation/functional_block/connector/header/sparkfun/spar_9228d8_b6/README.md) | [J3 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ACS723 IP+ pair reaches J2 and J3 pin 2. IP− goes to J4 and J3 pin 1. C2 loads VIOUT, exported directly here and amplified on e9043f. JP1 state unknown.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 23 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [J1](oomp_normalized/presentation/functional_blocks.html#B5) | Current sensor output | Pin 2 carries U1 VIOUT with C2 to ground. Pins 1 and 3 are VCC and GND. |
| [J3](oomp_normalized/presentation/functional_blocks.html#B6) | Current path | Pin 1 joins J4 and U1 IP− pins 3/4. Pin 2 joins J2 and U1 IP+ pins 1/2. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| J1.2 | Net-(U1-VIOUT) | U1.7 (VIOUT) | C2 1nF to GND | 15.17 |
| J3.2 | IP+ | J2.P$1 (1), U1.1 (IP+), U1.2 (IP+) | — | 13.63 |
| J3.1 | IP- | J4.P$1 (1), U1.3 (IP-), U1.4 (IP-) | — | 13.63 |
<!-- catalogue-blocks:end -->
