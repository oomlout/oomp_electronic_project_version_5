# pinpoint_tridev_adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 27 eligible references (44.4%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8 | 4 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0402_10_nano_farad`](https://oom.lt/electronic_capacitor_0402_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5 | 2 | [`electronic_resistor_0402_100_ohm`](https://oom.lt/electronic_resistor_0402_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0402_49900_ohm`](https://oom.lt/electronic_resistor_0402_49900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | D_Schottky | Diodes_SMD:SOD-323 | Component family was inferred, but package size was not. |
| J1 | RJ45 | polypoint:RJ45_8 | No supported OOMP component family could be inferred. |
| L1 | 22uH | polypoint:NR6045 | Component family was inferred, but package size was not. |
| P1 | SMA | polypoint:SMA_EDGE | No supported OOMP component family could be inferred. |
| P2 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P3 | SMA | polypoint:SMA_EDGE | No supported OOMP component family could be inferred. |
| P4 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P5 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P6 | CONN_02X10 | Pin_Headers:Pin_Header_Straight_2x10 | No supported OOMP component family could be inferred. |
| P7 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| R4 | 9.53K | Resistors_SMD:R_0402 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | AOZ1282CI | TO_SOT_Packages_SMD:SOT-23-6 | No supported OOMP component family could be inferred. |
| U2 | MAX8877 | TO_SOT_Packages_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U3 | 830S21 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U4 | 830S21 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/lab11/polypoint)


<!-- square:start -->
## Inside the board

[board_pattern_adapter](../board_pattern_adapter/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Differential timing input](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_rj45](../functional_block_connector_rj45/README.md) | J1, P7 |
| [AOZ1282CI buck stage](oomp_normalized/presentation/modules/B2.svg) | [functional_block_power_supply_switching_converter_buck](../functional_block_power_supply_switching_converter_buck/README.md) | U1, C1, C2, C4, R1, R3, R4, D1, L1 |
| [MAX8877 regulator](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_regulator](../functional_block_power_supply_regulator/README.md) | U2, C3, C5 |
| [Reference receiver](oomp_normalized/presentation/modules/B4.svg) | [functional_block_clock_receiver](../functional_block_clock_receiver/README.md) | U3, C7, R2 |
| [PPS receiver](oomp_normalized/presentation/modules/B5.svg) | [functional_block_clock_receiver](../functional_block_clock_receiver/README.md) | U4, C8, R5 |
| [SMA signal selection](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_coaxial](../functional_block_connector_coaxial/README.md) | P1, P2, P3, P5, C6 |
| [Expansion ports](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_header_power_data](../functional_block_connector_header_power_data/README.md) | P4, P6 |

[Input bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_input_bypass_capacitor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 0a21b19db7](https://github.com/lab11/polypoint/tree/0a21b19db7d00c0b0d9b523a54a6b243a5e64bac) · [Source manifest](../../config/part_details/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 12 placements, 0 missing models and 0 placements to review. 15 footprints remain unmatched.

Original design from [lab11/polypoint](https://github.com/lab11/polypoint). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_lab11_polypoint_pinpoint_tridev_adapter_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The adapter accepts differential reference and pulse signals with selectable paths to two SMA connectors.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

7 blocks · 100 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

The RJ45 carries timing and power. Check the source pin map and the selection links before connecting equipment. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
