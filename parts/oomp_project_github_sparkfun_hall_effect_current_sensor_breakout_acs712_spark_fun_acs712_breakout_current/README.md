# Hardware/SparkFun_ACS712_Breakout_v11

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_hall_effect_current_sensor_breakout_acs712_spark_fun_acs712_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

[![Studio render of the populated PCB](oomp_normalized/presentation/previews/pcb_studio.webp)](oomp_normalized/presentation/images/pcb_studio.png)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## OOMP component placement

[![OOMP component placement](oomp_normalized/presentation/previews/board.webp)](oomp_normalized/presentation/data/generated_data/src/board.png)

## Other board views

| Back placement | Mechanical drawing |
| :---: | :---: |
| [![Back placement](oomp_normalized/presentation/previews/board_bottom.webp)](oomp_normalized/presentation/data/generated_data/src/board_bottom.png) | [![Mechanical drawing](oomp_normalized/presentation/previews/board_mechanical.webp)](oomp_normalized/presentation/data/generated_data/src/board_mechanical.png) |

| Front pin labels |
| :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) |

## Component matching

OOMP matched **2 of 4 eligible references (50.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 9 footprints. The last render placed 2 component models.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| JP3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U$1 | 1 | [`electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712`](https://oom.lt/electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP1 | M01-SMTSO-256-ET | SMTSO-256-ET | No supported OOMP component family could be inferred. |
| JP2 | M01-SMTSO-256-ET | SMTSO-256-ET | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Hall-Effect_Current_Sensor_Breakout-ACS712)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2d359) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_hall_effect_current_sensor_breakout_acs712_spark_fun_acs712_breakout_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0018](../board_pattern_sensor_current/example/example_0018/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun ACS712 Breakout modules">](oomp_normalized/presentation/module_square.svg)

[Current sensor](#circuit-1) | [Electrical standoff](#circuit-2) | [Power and data header](#circuit-3)

<a name="circuit-1"></a>
### Current sensor · U$1 · ACS712

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor · U$1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2d359&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [acs712](../../navigation/functional_block/sensor/current/acs712/README.md) / [example_0003](../functional_block_sensor_current_acs712/example/example_0003/README.md) | [U$1 ACS712](https://oom.lt/electronic_ic_sensor_hall_effect_current_sensor_soic_8_allegro_acs712) |

<a name="circuit-2"></a>
### Electrical standoff · 2 × M01-SMTSO-256-ET

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Electrical standoff · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2d359&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0024](../functional_block_connector_electrical_standoff/example/example_0024/README.md) | JP1 M01-SMTSO-256-ET (unmatched) |
| [B3 · Electrical standoff · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2d359&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [electrical_standoff](../../navigation/functional_block/connector/electrical_standoff/README.md) / [example_0025](../functional_block_connector_electrical_standoff/example/example_0025/README.md) | JP2 M01-SMTSO-256-ET (unmatched) |

<a name="circuit-3"></a>
### Power and data header · JP3 · 4 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d2d359&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2710](../functional_block_connector_header/example/example_2710/README.md)<br>JP3 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP3 M04PTH](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

ACS712 IP+ pair on JP1 and IP− pair on JP2 are separate from the supply and output header. No onboard FILT capacitor appears, unlike 995e57.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

4 blocks · 14 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

### Header functions

| Header | Function | Signal access |
|---|---|---|
| [JP3](oomp_normalized/presentation/functional_blocks.html#B4) | Current signal and filter | Pins 1–4 carry VCC, U$1 VOUT, U$1 FILT and GND. No onboard filter capacitor is shown. |

### Signal connections

Each row follows one net. Length covers all track segments on that net, excluding arcs, zones and via barrels.

| Contact | Signal | Direct contacts | Resistor and capacitor branches | Track mm |
|---|---|---|---|---:|
| JP3.3 | FILT | U$1.6 (FILT) | — | 6.54 |
| JP3.2 | VOUT | U$1.7 (VOUT) | — | 6.61 |
<!-- catalogue-blocks:end -->
