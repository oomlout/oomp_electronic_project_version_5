# esp32-mqtt-bot

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_mqtt_bot_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_mqtt_bot_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 5 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 4 other references. The PCB contains 5 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D2 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D3 | LED_SMD_5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| R1 | A1050 | OptoDevice:R_LDR_D6.4mm_P3.4mm_Vertical | Component family was inferred, but package size was not. |
| U1 | ESP32-WROOM-32 | RF_Module:ESP32-WROOM-32 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md) / [Example 45](../board_pattern_mcu_esp32/example/example_0045/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [ESP32-WROOM-32](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 85](../functional_block_controller_microcontroller_esp32/example/example_0085/README.md) | U1 |
| [Rail bias](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2604](../functional_block_analog_rail_bias/example/example_2604/README.md) | R1 |
| [Status](oomp_normalized/presentation/modules/B3.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 467](../functional_block_indicator_status/example/example_0467/README.md) | D1 |
| [Status](oomp_normalized/presentation/modules/B4.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 467](../functional_block_indicator_status/example/example_0467/README.md) | D2 |
| [Status](oomp_normalized/presentation/modules/B5.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 467](../functional_block_indicator_status/example/example_0467/README.md) | D3 |

[Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_mqtt_bot_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_mqtt_bot_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_mqtt_bot_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP32. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 59 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
