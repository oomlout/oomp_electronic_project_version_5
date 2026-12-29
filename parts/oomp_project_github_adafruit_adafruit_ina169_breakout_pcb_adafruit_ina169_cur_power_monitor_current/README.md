# Adafruit INA169 CurPowerMonitor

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

OOMP matched **9 of 10 eligible references (90.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RSHUNT0 | 1 | [`electronic_resistor_2512_0_1_ohm`](https://oom.lt/electronic_resistor_2512_0_1_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_high_side_current_monitor_sot_23_5_texas_instruments_ina169na_3k`](https://oom.lt/electronic_ic_power_management_high_side_current_monitor_sot_23_5_texas_instruments_ina169na_3k) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U$7, U$8, U$9, U$10 | 4 | [`mechanical_mounting_hole_2_5_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_2_5_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | TERMBLOCK_1X2 | TERMBLOCK_1X2-3.5MM | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/adafruit/Adafruit-INA169-Breakout-PCB)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_ina169_breakout_pcb_adafruit_ina169_cur_power_monitor_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [sensor](../../navigation/board_pattern/sensor/README.md) / [current](../../navigation/board_pattern/sensor/current/README.md) / [example_0005](../board_pattern_sensor_current/example/example_0005/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Adafruit INA169 Cur Power Monitor modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0113/README.md) |

[Current sensor](#circuit-1) | [Current sensor](#circuit-2) | [Rail bias](#circuit-3) | [Power and data header](#circuit-4) | [Terminal](#circuit-5)

<a name="circuit-1"></a>
### Current sensor · U1 · INA169

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Current sensor · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [ina169](../../navigation/functional_block/sensor/current/ina169/README.md) / [example_0001](../functional_block_sensor_current_ina169/example/example_0001/README.md)<br>↳ Local bypass · C1 0.1µF · VCC to GND | [U1 INA169](https://oom.lt/electronic_ic_power_management_high_side_current_monitor_sot_23_5_texas_instruments_ina169na_3k) · [C1 0.1µF](https://oom.lt/electronic_capacitor_0805_100_nano_farad) |

<a name="circuit-2"></a>
### Current sensor · RSHUNT0 · 0.1/1% (PT2512FK-070R1L)

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Current sensor · RSHUNT0](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [sensor](../../navigation/functional_block/sensor/README.md) / [current](../../navigation/functional_block/sensor/current/README.md) / [shunt](../../navigation/functional_block/sensor/current/shunt/README.md) / [example_0001](../functional_block_sensor_current_shunt/example/example_0001/README.md) | [RSHUNT0 0.1/1% (PT2512FK-070R1L)](https://oom.lt/electronic_resistor_2512_0_1_ohm) |

<a name="circuit-3"></a>
### Rail bias · R1 · 10K

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0084](../functional_block_analog_rail_bias/example/example_0084/README.md) | [R1 10K](https://oom.lt/electronic_resistor_0805_10000_ohm) |

<a name="circuit-4"></a>
### Power and data header · JP1 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_0160](../functional_block_connector_header/example/example_0160/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 HEADER-1X570MIL](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-5"></a>
### Terminal · J1 · TERMBLOCK_1X2

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1d317c&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0012](../functional_block_connector_terminal/example/example_0012/README.md) | J1 TERMBLOCK_1X2 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 18 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
