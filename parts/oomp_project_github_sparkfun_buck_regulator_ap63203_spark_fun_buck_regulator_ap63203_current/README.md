# SparkFun Buck Regulator - AP63203/Hardware/SparkFun Buck Regulator - AP63203

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_buck_regulator_ap63203_current/oomp_normalized/presentation/board_explorer.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 17 eligible references (82.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 45 other references. The PCB contains 45 footprints. The last render placed 8 component models. Check model coverage for L1, C1, U1, J1, J3. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | unmatched |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| C3, C4 | 2 | [`electronic_capacitor_0603_22_micro_farad`](https://oom.lt/electronic_capacitor_0603_22_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_302_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_302_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | excluded |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_5_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R1, R2 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | placed |
| U1 | 1 | [`electronic_ic_power_management_buck_converter_3_3_volt_tsot_23_6_diodes_incorporated_ap63203wu_7`](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_tsot_23_6_diodes_incorporated_ap63203wu_7) | Family, package and contact count agree. The catalogue order is representative only. | unmatched |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | CONN_04SCREW | SCREWTERMINAL-3.5MM-4 | Component family was inferred, but package size was not. |
| J3 | POWER_JACK | POWER_JACK_PTH_SLOT | No supported OOMP component family could be inferred. |
| L1 | 4.7μH | INDUCTOR_4X4MM | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/Buck_Regulator_AP63203)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_buck_regulator_ap63203_spark_fun_buck_regulator_ap63203_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [power](../../navigation/board_pattern/power/README.md) / [converter](../../navigation/board_pattern/power/converter/README.md) / [buck](../../navigation/board_pattern/power/converter/buck/README.md) / [example_0008](../board_pattern_power_converter_buck/example/example_0008/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Buck Regulator AP63203 modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Component role](../component_role/README.md) | [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0520/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0581/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0362/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0507/README.md) |

[Switching converter](#circuit-1) | [Enable](#circuit-2) | [Indicator](#circuit-3) | [Power and data header](#circuit-4) | [Power](#circuit-5) | [Terminal](#circuit-6)

<a name="circuit-1"></a>
### Switching converter · U1 · AP63203

A switching converter changes the supply voltage.

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Switching converter · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [switching_converter](../../navigation/functional_block/power_supply/switching_converter/README.md) / [buck](../../navigation/functional_block/power_supply/switching_converter/buck/README.md) / [ap63203](../../navigation/functional_block/power_supply/switching_converter/buck/ap63203/README.md) / [example_0001](../functional_block_power_supply_switching_converter_buck_ap63203/example/example_0001/README.md)<br>↳ Input bypass · C1 10uF · VIN to GND | [U1 AP63203](https://oom.lt/electronic_ic_power_management_buck_converter_3_3_volt_tsot_23_6_diodes_incorporated_ap63203wu_7) · L1 4.7μH (unmatched) · [C2 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C1 10uF](https://oom.lt/electronic_capacitor_1210_10_micro_farad) · [C3 22uF](https://oom.lt/electronic_capacitor_0603_22_micro_farad) · [C4 22uF](https://oom.lt/electronic_capacitor_0603_22_micro_farad) |

<a name="circuit-2"></a>
### Enable · R1 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Enable · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [enable](../../navigation/functional_block/power_supply/enable/README.md) / [divider](../../navigation/functional_block/power_supply/enable/divider/README.md) / [example_0001](../functional_block_power_supply_enable_divider/example/example_0001/README.md) | [R1 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) · [R2 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-3"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0362](../functional_block_indicator_status_power/example/example_0362/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R3 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · PWR0 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Power and data header · J2 · 5 pads · 2.54 mm

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Power and data header · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [header](../../navigation/functional_block/connector/header/README.md) / [example_2451](../functional_block_connector_header/example/example_2451/README.md)<br>J2 · [functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power_and_data](../../navigation/functional_block/connector/power_and_data/README.md) / [header](../../navigation/functional_block/connector/power_and_data/header/README.md) / [2_54_mm](../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | [J2 CONN_05NO_SILK](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_5_pin) |

<a name="circuit-5"></a>
### Power · J3 · POWER_JACK

The connector carries power.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Power · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [power](../../navigation/functional_block/connector/power/README.md) / [example_0026](../functional_block_connector_power/example/example_0026/README.md) | J3 POWER_JACK (unmatched) |

<a name="circuit-6"></a>
### Terminal · J1 · CONN_04SCREW

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Terminal · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a0ebf4&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [terminal](../../navigation/functional_block/connector/terminal/README.md) / [example_0217](../functional_block_connector_terminal/example/example_0217/README.md) | J1 CONN_04SCREW (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

FB directly senses 3.3V after L1. C2 connects BST to SW. R1 and R2 are equal EN divider legs. The larger variant adds J1, J3 and the PWR0 indicator branch.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

6 blocks · 38 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.

<details>
<summary>Supply and control connections</summary>

CAD names and pin membership only. No inferred direction, fitted state, voltage, current or continuity.

| Signal | CAD labels | Terminals | Blocks | Whole net (mm) |
|---|---|---:|---|---:|
| `3.3V` | feedback, supply | 7 | B1, B6, B4, B3 | 2.51 |
| `EN` | control | 4 | B4, B2, B1 | 20.58 |
| `GND` | return | 11 | B1, B3, B6, B4, B5, B2 | 0.00 |
| `Net-(L1-1)` | switch_node | 3 | B1 | 0.00 |
| `Net-(U1-BST)` | switch_node | 2 | B1 | 2.43 |
| `VIN` | supply | 6 | B1, B6, B4, B5, B2 | 17.51 |

Copper groups without assigned contact pairs are listed separately in the analysis.

Lengths include whole straight segments only. Zones, arcs and via barrels are excluded.

See [the pin list](oomp_normalized/analysis/functional_blocks.yaml) under `power_evidence`.

</details>
<!-- catalogue-blocks:end -->
