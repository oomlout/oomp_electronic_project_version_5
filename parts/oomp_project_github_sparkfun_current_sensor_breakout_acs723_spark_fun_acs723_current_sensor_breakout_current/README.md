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

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0011](../board_pattern_sensor_current/example/example_0011/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun ACS723 Current Sensor Breakout modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0527/README.md) |

[Current sensor](#circuit-1) | [Mode](#circuit-2) | [Electrical standoff](#circuit-3) | [Power and data header](#circuit-4) | [Data only header](#circuit-5)

<a name="circuit-1"></a>
### Current sensor · U1 · ACS723

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs723](../../navigation/functional_block/sensor/current/acs723/README.md) / [example_0001](../functional_block_sensor_current_acs723/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1uF · VCC to GND | U1 ACS723 (unmatched) · [C2 1nF](https://oom.lt/electronic_capacitor_0603_1_nano_farad) · [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-2"></a>
### Mode · JP1 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Mode · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [mode](../../navigation/functional_block/configuration/mode/README.md) / [example_0063](../functional_block_configuration_mode/example/example_0063/README.md) | JP1 JUMPER-SMT_2_NO_SILK (unmatched) · [R1 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-3"></a>
### Electrical standoff · 2 × M01-SMTSO-256-ET

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Electrical standoff · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0019](../functional_block_connector_electrical_standoff/example/example_0019/README.md) | J2 M01-SMTSO-256-ET (unmatched) |
| [B4 · Electrical standoff · J4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0020](../functional_block_connector_electrical_standoff/example/example_0020/README.md) | J4 M01-SMTSO-256-ET (unmatched) |

<a name="circuit-4"></a>
### Power and data header · J1 · 3 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power and data header · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2348](../functional_block_connector_header/example/example_2348/README.md)<br>J1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J1 455-1750-1-ND](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) |

<a name="circuit-5"></a>
### Data only header · J3 · 2 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Data only header · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9228d8&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2349](../functional_block_connector_header/example/example_2349/README.md)<br>J3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [J3 M021X02_NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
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
