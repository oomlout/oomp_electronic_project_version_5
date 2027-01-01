# Seeeduino Clicker

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **0 of 9 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 5 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CHARGER | Lipo_Charger_Step_Up_5V | LipoStepUp5V:Lipo Step Up | Component family was inferred, but package size was not. |
| CHARGER1 | Lipo_Charger_Step_Up_5V | LipoStepUp5V:Lipo Step Up | Component family was inferred, but package size was not. |
| MX1 | SW_PUSH | Clicker:Switch | No supported OOMP component family could be inferred. |
| OLED1 | OLED | Clicker:Oled 128x32 | Component family was inferred, but package size was not. |
| R1 | 10k | Clicker:Resistor | Component family was inferred, but package size was not. |
| R 10k | 10k | Clicker:Resistor | Component family was inferred, but package size was not. |
| SEEEDUINO | SeeeduinoXIAO | seeeduino:Seeeduino XIAO-MOUDLE14P-2.54-21X17.8MM | No supported OOMP component family could be inferred. |
| SEEEDUINO1 | SeeeduinoXIAO | seeeduino:Seeeduino XIAO-MOUDLE14P-2.54-21X17.8MM | No supported OOMP component family could be inferred. |
| SW | SW_PUSH | Clicker:Switch | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Aplyard/Oled-Clicker)


<!-- square:start -->
## Inside the board

[board_pattern_display_oled](../board_pattern_display_oled/README.md) / [Example 35](../board_pattern_display_oled/example/example_0035/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Resistor](oomp_normalized/presentation/modules/B1.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) / [Example 3769](../functional_block_analog_resistor/example/example_3769/README.md) | R1 |
| [Charger](oomp_normalized/presentation/modules/B2.svg) | [functional_block_battery_charger](../functional_block_battery_charger/README.md) / [Example 68](../functional_block_battery_charger/example/example_0068/README.md) | CHARGER |
| [Charger](oomp_normalized/presentation/modules/B3.svg) | [functional_block_battery_charger](../functional_block_battery_charger/README.md) / [Example 69](../functional_block_battery_charger/example/example_0069/README.md) | CHARGER1 |
| [Status](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 532](../functional_block_indicator_status/example/example_0532/README.md) | OLED1 |
| [Switch](oomp_normalized/presentation/modules/B5.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) / [Example 871](../functional_block_input_switch/example/example_0871/README.md) | MX1 |
| [Switch](oomp_normalized/presentation/modules/B6.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) / [Example 872](../functional_block_input_switch/example/example_0872/README.md) | SW |
| [10k](oomp_normalized/presentation/modules/B7.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 1364](../functional_block_unresolved_device/example/example_1364/README.md) | R 10k |
| [Lipo 400mah 3.7v](oomp_normalized/presentation/modules/B8.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 1366](../functional_block_unresolved_device/example/example_1366/README.md) | BT1 |
| [SeeeduinoXIAO](oomp_normalized/presentation/modules/B9.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 1367](../functional_block_unresolved_device/example/example_1367/README.md) | SEEEDUINO |
| [SeeeduinoXIAO](oomp_normalized/presentation/modules/B10.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 1365](../functional_block_unresolved_device/example/example_1365/README.md) | SEEEDUINO1 |

[I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

**Review required.** Confirm functional roles, device identity and assembly options from the source.

[Source at 35fc9adfa3](https://github.com/Aplyard/Oled-Clicker/tree/35fc9adfa3167737d3f36cb051b724516a3d33d5) · [Source manifest](../../config/part_details/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [Aplyard/Oled-Clicker](https://github.com/Aplyard/Oled-Clicker). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_aplyard_oled_clicker_seeeduino_clicker_current/original/upstream/3-README.md)

The upstream notices include possible use restrictions. Check the terms for the hardware before redistribution.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including OLED. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

10 blocks · 63 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
