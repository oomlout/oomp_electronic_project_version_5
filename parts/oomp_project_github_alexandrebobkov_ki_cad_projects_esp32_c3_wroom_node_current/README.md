# esp32-c3-wroom-node

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 8 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 11 other references. The PCB contains 8 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | Project_Box_Board_65x40 | Alexander Footprint Library:Board_65-40 | No supported OOMP component family could be inferred. |
| J1 | USB-C_Receptacle_PowerOnly_6P_MOLEX-2171750001 | Alexander Footprint Library:USB-C MOLEX 2171750001 | Component family was inferred, but package size was not. |
| J2 | USB-C_Receptacle_Data_16P_GCT-USB4085 | Alexander Footprint Library:USB-C GCT CONN16_USB4085-GF-A | Component family was inferred, but package size was not. |
| R1 | R | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R2 | R | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R3 | R | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R4 | R | Resistor_SMD:R_1210_3225Metric_Pad1.30x2.65mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| U1 | ESP32-C3-WROOM-02U-N4 | Alexander Footprint Library:ESP32-C3-WROOM-02U_EXP | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md) / [Example 48](../board_pattern_mcu_esp32/example/example_0048/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [ESP32-C3-WROOM-02U-N4](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 75](../functional_block_controller_microcontroller_esp32/example/example_0075/README.md) | U1 |
| [Rail bias](oomp_normalized/presentation/modules/B2.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2580](../functional_block_analog_rail_bias/example/example_2580/README.md) | R1 |
| [Rail bias](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2581](../functional_block_analog_rail_bias/example/example_2581/README.md) | R2 |
| [Rail bias](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2582](../functional_block_analog_rail_bias/example/example_2582/README.md) | R3 |
| [Rail bias](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2583](../functional_block_analog_rail_bias/example/example_2583/README.md) | R4 |
| [Usb](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_usb](../functional_block_connector_usb/README.md) / [Example 428](../functional_block_connector_usb/example/example_0428/README.md) | J2 |
| [Usb](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_usb](../functional_block_connector_usb/README.md) / [Example 429](../functional_block_connector_usb/example/example_0429/README.md) | J1 |
| [Project_Box_Board_65x40](oomp_normalized/presentation/modules/B8.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 397](../functional_block_unresolved_device/example/example_0397/README.md) | H1 |

[USB receptacle](oomp_normalized/presentation/classifications/component_role_connector_usb_receptacle.svg) · [USB data](oomp_normalized/presentation/classifications/interface_digital_usb.svg)

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 0 placements, 0 missing models and 0 placements to review. 8 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_c3_wroom_node_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP32. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 69 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
