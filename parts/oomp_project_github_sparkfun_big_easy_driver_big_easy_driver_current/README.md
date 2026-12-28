# Hardware/BigEasyDriver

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

OOMP matched **32 of 44 eligible references (72.7%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 56 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8, C9, C11 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C10 | 1 | [`electronic_capacitor_0603_220_nano_farad`](https://oom.lt/electronic_capacitor_0603_220_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1, JP6 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP3, JP10, JP14 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP8, JP9 | 2 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR_LED0 | 1 | [`electronic_led_0603_yellow`](https://oom.lt/electronic_led_0603_yellow) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R10, R11, R12, R20 | 9 | [`electronic_resistor_0603_20000_ohm`](https://oom.lt/electronic_resistor_0603_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_390_ohm`](https://oom.lt/electronic_resistor_0603_390_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_0603_240_ohm`](https://oom.lt/electronic_resistor_0603_240_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R14, R15 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R13 | 1 | [`electronic_resistor_0603_8200_ohm`](https://oom.lt/electronic_resistor_0603_8200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C14 | 47uF | PANASONIC_D | Component family was inferred, but package size was not. |
| D1 | B340A-13-F | DO-214AC | Component family was inferred, but package size was not. |
| IC1 | A4988ALT1 | QFN-28-5MM_ALT1 | No supported OOMP component family could be inferred. |
| IC2 | LM317L | SCHMALZHAUS_SOT89 | No supported OOMP component family could be inferred. |
| JP5 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP7 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| JP11 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP12 | M04SCREW_LOCK | SCREWTERMINAL-3.5MM-4_LOCK | No supported OOMP component family could be inferred. |
| JP13 | M023.5MM_LOCK | SCREWTERMINAL-3.5MM-2_LOCK | No supported OOMP component family could be inferred. |
| R16 | 10K | TRIMPOT-3MM-2 | PCB pad count or mounting type conflicts with the inferred part. |
| R18 | .11 | R2010 | Component family was inferred, but package size was not. |
| R19 | .11 | R2010 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Big_Easy_Driver)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_big_easy_driver_big_easy_driver_current/functional_blocks.html)

Recorded pattern · [board_pattern](../../navigation/board_pattern/README.md) / [driver](../../navigation/board_pattern/driver/README.md) / [stepper](../../navigation/board_pattern/driver/stepper/README.md) / [example_0005](../board_pattern_driver_stepper/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Big Easy Driver modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Regulating element](../component_role_power_supply_regulating_element/example/example_0335/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0154/README.md) |

[Linear regulator](#circuit-1) | [Indicator](#circuit-2) | [Motor](#circuit-3) | [Capacitor](#circuit-4) | [Current sense](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Trimmer](#circuit-8) | [Contact](#circuit-9) | [Power header](#circuit-10) | [Data only header](#circuit-11) | [Power and data header](#circuit-12) | [Winding outputs header](#circuit-13) | [Terminal](#circuit-14) | [VCC rail bypass](#circuit-15) | [Charge pump](#circuit-16) | [Flying capacitor](#circuit-17) | [Reset bias](#circuit-18) | [Series diode](#circuit-19) | [Test contacts](#circuit-20)

<a name="circuit-1"></a>
### Linear regulator · IC2 · LM317L

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · IC2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [example_0079](../functional_block_power_supply_linear_regulator/example/example_0079/README.md) | IC2 LM317L (unmatched) · [R6 390](https://oom.lt/electronic_resistor_0603_390_ohm) · [R7 330](https://oom.lt/electronic_resistor_0603_330_ohm) · [R8 240](https://oom.lt/electronic_resistor_0603_240_ohm) · UNK3/5V0 SOLDERJUMPERNO (unmatched) · APWR0 SOLDERJUMPERTRACE (unmatched) |

<a name="circuit-2"></a>
### Indicator · PWR_LED0 · YELLOW

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Indicator · PWR_LED0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0245](../functional_block_indicator_status_power/example/example_0245/README.md) | [PWR_LED0 YELLOW](https://oom.lt/electronic_led_0603_yellow) · [R9 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-3"></a>
### Motor · IC1 · A4988ALT1

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Motor · IC1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [drive](../../navigation/functional_block/drive/README.md) / [motor](../../navigation/functional_block/drive/motor/README.md) / [a4988](../../navigation/functional_block/drive/motor/a4988/README.md) / [example_0002](../functional_block_drive_motor_a4988/example/example_0002/README.md) | IC1 A4988ALT1 (unmatched) · [C10 .22uF](https://oom.lt/electronic_capacitor_0603_220_nano_farad) |

<a name="circuit-4"></a>
### Capacitor · 2 × .1uf · .1uF + 1 more

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Capacitor · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1181](../functional_block_analog_capacitor/example/example_1181/README.md) | [C1 .1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B5 · Capacitor · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1182](../functional_block_analog_capacitor/example/example_1182/README.md) | [C8 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B6 · Capacitor · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1182](../functional_block_analog_capacitor/example/example_1182/README.md) | [C9 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B7 · Capacitor · C14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_1183](../functional_block_analog_capacitor/example/example_1183/README.md) | C14 47uF (unmatched) |

<a name="circuit-5"></a>
### Current sense · 2 × .11

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Current sense · R18](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0013](../functional_block_analog_current_sense/example/example_0013/README.md) | R18 .11 (unmatched) |
| [B9 · Current sense · R19](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [current_sense](../../navigation/functional_block/analog/current_sense/README.md) / [example_0014](../functional_block_analog_current_sense/example/example_0014/README.md) | R19 .11 (unmatched) |

<a name="circuit-6"></a>
### Rail bias · 8 × 20K · 8.2K

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1383](../functional_block_analog_rail_bias/example/example_1383/README.md) | [R1 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B11 · Rail bias · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1384](../functional_block_analog_rail_bias/example/example_1384/README.md) | [R10 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B12 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1385](../functional_block_analog_rail_bias/example/example_1385/README.md) | [R11 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B13 · Rail bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1386](../functional_block_analog_rail_bias/example/example_1386/README.md) | [R12 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B14 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1387](../functional_block_analog_rail_bias/example/example_1387/README.md) | [R2 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B15 · Rail bias · R20](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1388](../functional_block_analog_rail_bias/example/example_1388/README.md) | [R20 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B16 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1389](../functional_block_analog_rail_bias/example/example_1389/README.md) | [R3 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B17 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1390](../functional_block_analog_rail_bias/example/example_1390/README.md) | [R4 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |
| [B18 · Rail bias · R13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1391](../functional_block_analog_rail_bias/example/example_1391/README.md) | [R13 8.2K](https://oom.lt/electronic_resistor_0603_8200_ohm) |

<a name="circuit-7"></a>
### Resistor · 2 × 1K

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Resistor · R14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0825](../functional_block_analog_resistor/example/example_0825/README.md) | [R14 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |
| [B20 · Resistor · R15](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0826](../functional_block_analog_resistor/example/example_0826/README.md) | [R15 1K](https://oom.lt/electronic_resistor_0603_1000_ohm) |

<a name="circuit-8"></a>
### Trimmer · R16 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B21 · Trimmer · R16](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [trimmer](../../navigation/functional_block/analog/trimmer/README.md) / [example_0007](../functional_block_analog_trimmer/example/example_0007/README.md) | R16 10K (unmatched) |

<a name="circuit-9"></a>
### Contact · 3 × PAD

| Circuit and taxonomy | Components |
|---|---|
| [B22 · Contact · U$3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0250](../functional_block_connector_contact/example/example_0250/README.md) | U$3 PAD (unmatched) |
| [B23 · Contact · U$4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0251](../functional_block_connector_contact/example/example_0251/README.md) | U$4 PAD (unmatched) |
| [B24 · Contact · U$5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [contact](../../navigation/functional_block/connector/contact/README.md) / [example_0252](../functional_block_connector_contact/example/example_0252/README.md) | U$5 PAD (unmatched) |

<a name="circuit-10"></a>
### Power header · JP1 · 2 pads · 2.54 mm

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B25 · Power header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2025](../functional_block_connector_header/example/example_2025/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [header](../../navigation/functional_block/connector/power/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | [JP1 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |

<a name="circuit-11"></a>
### Data only header · 2 pads · 2.54 mm · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Data only header · JP6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2026](../functional_block_connector_header/example/example_2026/README.md)<br>JP6 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP6 M02PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) |
| [B27 · Data only header · JP10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2027](../functional_block_connector_header/example/example_2027/README.md)<br>JP10 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [data](../../navigation/functional_block/connector/data/README.md) / [header](../../navigation/functional_block/connector/data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | [JP10 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-12"></a>
### Power and data header · JP14 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Power and data header · JP14](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2028](../functional_block_connector_header/example/example_2028/README.md)<br>JP14 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP14 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-13"></a>
### Winding outputs header · JP3 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Winding outputs header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2029](../functional_block_connector_header/example/example_2029/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [unclassified](../../navigation/functional_block/connector/unclassified/README.md) / [header](../../navigation/functional_block/connector/unclassified/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |

<a name="circuit-14"></a>
### Terminal · 3 × M04SCREW_LOCK · 2 × M023.5MM_LOCK

| Circuit and taxonomy | Components |
|---|---|
| [B30 · Terminal · JP13](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B30)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0202](../functional_block_connector_terminal/example/example_0202/README.md) | JP13 M023.5MM_LOCK (unmatched) |
| [B31 · Terminal · JP7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B31)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0203](../functional_block_connector_terminal/example/example_0203/README.md) | JP7 M023.5MM_LOCK (unmatched) |
| [B32 · Terminal · JP11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B32)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0204](../functional_block_connector_terminal/example/example_0204/README.md) | JP11 M04SCREW_LOCK (unmatched) |
| [B33 · Terminal · JP12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B33)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0205](../functional_block_connector_terminal/example/example_0205/README.md) | JP12 M04SCREW_LOCK (unmatched) |
| [B34 · Terminal · JP5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B34)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0206](../functional_block_connector_terminal/example/example_0206/README.md) | JP5 M04SCREW_LOCK (unmatched) |

<a name="circuit-15"></a>
### VCC rail bypass · .1uf · 1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B35 · VCC rail bypass · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B35)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1130](../functional_block_power_supply_bypass/example/example_1130/README.md) | [C7 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B36 · VCC rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B36)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0958](../functional_block_power_supply_bypass/example/example_0958/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-16"></a>
### Charge pump · C11 · .1uf

| Circuit and taxonomy | Components |
|---|---|
| [B37 · Charge pump · C11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B37)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [charge_pump](../../navigation/functional_block/power_supply/charge_pump/README.md) / [example_0020](../functional_block_power_supply_charge_pump/example/example_0020/README.md) | [C11 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-17"></a>
### Flying capacitor · C6 · .1uf

| Circuit and taxonomy | Components |
|---|---|
| [B38 · Flying capacitor · C6](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B38)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [flying_capacitor](../../navigation/functional_block/power_supply/flying_capacitor/README.md) / [example_0006](../functional_block_power_supply_flying_capacitor/example/example_0006/README.md) | [C6 .1uf](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-18"></a>
### Reset bias · R5 · 20K

| Circuit and taxonomy | Components |
|---|---|
| [B39 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B39)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0118](../functional_block_programming_reset_bias/example/example_0118/README.md) | [R5 20K](https://oom.lt/electronic_resistor_0603_20000_ohm) |

<a name="circuit-19"></a>
### Series diode · D1 · B340A-13-F

| Circuit and taxonomy | Components |
|---|---|
| [B40 · Series diode · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B40)<br>[functional_block](../../navigation/functional_block/README.md) / [protection](../../navigation/functional_block/protection/README.md) / [series_diode](../../navigation/functional_block/protection/series_diode/README.md) / [example_0007](../functional_block_protection_series_diode/example/example_0007/README.md) | D1 B340A-13-F (unmatched) |

<a name="circuit-20"></a>
### Test contacts · TP1 · TPPAD1-13

| Circuit and taxonomy | Components |
|---|---|
| [B41 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6aaae5&block=B41)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0754](../functional_block_test_contact/example/example_0754/README.md) | TP1 TPPAD1-13 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

D1 feeds V+ from JP1 and JP7. R16 sets CUR_REF. U$3 to U$5 are small lands paired with IC1 pads 7, 20 and 25. APWR0 links 5V_ALT to VCC. Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

41 blocks · 134 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Original Eagle schematic and PCB agree. Converted sheet connectivity differs. Use the recorded source overlay.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP1](oomp_normalized/presentation/functional_blocks.html#B25) | Motor supply | Pin 2 feeds D1 to V+. Pin 1 is GND. JP7 shares the pair. |
| [JP6](oomp_normalized/presentation/functional_blocks.html#B26) | Enable and mode | ENABLE and MS1 reach IC1 and JP13. |
| [JP10](oomp_normalized/presentation/functional_blocks.html#B27) | Stepper modes | MS2, MS3, RESET and SLEEP reach IC1 and JP11. |
| [JP14](oomp_normalized/presentation/functional_blocks.html#B28) | Step and direction | DIR_IN and STEP_IN reach IC1 via R14 and R15. VCC and GND are separate contacts. |
| [JP3](oomp_normalized/presentation/functional_blocks.html#B29) | Winding outputs | COILA± and COILB± reach IC1 and parallel JP5. |
<!-- catalogue-blocks:end -->
