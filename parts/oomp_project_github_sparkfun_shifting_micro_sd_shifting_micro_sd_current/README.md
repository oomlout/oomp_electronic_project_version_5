# Hardware/Shifting_microSD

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

OOMP matched **11 of 12 eligible references (91.7%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| JP1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_7_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d`](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U2 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| JP2 | USD_CONNECTOR | MICRO-SD-SOCKET-PP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Shifting_microSD)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_shifting_micro_sd_shifting_micro_sd_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [storage](../../navigation/board_pattern/storage/README.md) / [example_0004](../board_pattern_storage/example/example_0004/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Shifting micro SD modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0496/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0531/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0698/README.md) |

[Linear regulator](#circuit-1) | [Rail bias](#circuit-2) | [Power and data header](#circuit-3) | [Microsd socket](#circuit-4) | [Txb0104](#circuit-5) | [VCC rail bypass](#circuit-6) | [Test contacts](#circuit-7)

<a name="circuit-1"></a>
### Linear regulator · U2 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Linear regulator · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0143](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0143/README.md)<br>↳ Input bypass · C1 1.0uF · VCC to GND<br>↳ Output bypass · C2 1.0uF · 3.3V to GND<br>↳ Output bypass · C4 0.1uF · 3.3V to GND | [U2 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C2 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Rail bias · 4 × 100k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1959](../functional_block_analog_rail_bias/example/example_1959/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B3 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1960](../functional_block_analog_rail_bias/example/example_1960/README.md) | [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B4 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1961](../functional_block_analog_rail_bias/example/example_1961/README.md) | [R3 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |
| [B5 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_1962](../functional_block_analog_rail_bias/example/example_1962/README.md) | [R4 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Power and data header · JP1 · 7 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Power and data header · JP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2792](../functional_block_connector_header/example/example_2792/README.md)<br>JP1 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [JP1 M07](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_7_pin) |

<a name="circuit-4"></a>
### Microsd socket · JP2 · USD_CONNECTOR

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Microsd socket · JP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [microsd_socket](../../navigation/functional_block/connector/microsd_socket/README.md) / [example_0007](../functional_block_connector_microsd_socket/example/example_0007/README.md) | JP2 USD_CONNECTOR (unmatched) |

<a name="circuit-5"></a>
### Txb0104 · U1 · TXB0104

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Txb0104 · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [level_translation](../../navigation/functional_block/level_translation/README.md) / [integrated](../../navigation/functional_block/level_translation/integrated/README.md) / [txb0104](../../navigation/functional_block/level_translation/integrated/txb0104/README.md) / [example_0010](../functional_block_level_translation_integrated_txb0104/example/example_0010/README.md) | [U1 TXB0104](https://oom.lt/electronic_ic_interface_bidirectional_level_translator_4_bit_soic_14_texas_instruments_txb0104d) |

<a name="circuit-6"></a>
### VCC rail bypass · C3 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B9 · VCC rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0982](../functional_block_power_supply_bypass/example/example_0982/README.md) | [C3 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-7"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc4543&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_1117](../functional_block_test_contact/example/example_1117/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U1 A1 to A4 serve CS, DI, SCK and DO. VCCA and OE join 3.3V. VCCB joins VCC. CD bypasses U1.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 53 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
