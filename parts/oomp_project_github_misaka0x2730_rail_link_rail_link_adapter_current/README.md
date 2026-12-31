# RailLink_Adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_misaka0x2730_rail_link_rail_link_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_misaka0x2730_rail_link_rail_link_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 7 eligible references (28.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 7 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_dual_row_6_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J6 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | RailLink | Connector_PinSocket_2.54mm:PinSocket_2x05_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | 10-pin Cortex Debug | Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J4 | Standard JTAG | Connector_IDC:IDC-Header_2x10_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J5 | 20-pin Cortex Debug + ETM | Connector_PinHeader_1.27mm:PinHeader_2x10_P1.27mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J7 | Ilya | Connector_JST:JST_XH_S6B-XH-A_1x06_P2.50mm_Horizontal | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Misaka0x2730/RailLink)


<!-- square:start -->
## Inside the board

[board_pattern_adapter_debug](../board_pattern_adapter_debug/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [RailLink port](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_debug](../functional_block_connector_debug/README.md) | J1 |
| [Cortex debug ports](oomp_normalized/presentation/modules/B2.svg) | [functional_block_connector_debug](../functional_block_connector_debug/README.md) | J2, J5 |
| [Standard JTAG port](oomp_normalized/presentation/modules/B3.svg) | [functional_block_connector_debug](../functional_block_connector_debug/README.md) | J4 |
| [Compact probe ports](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_debug](../functional_block_connector_debug/README.md) | J3, J7 |
| [UART port](oomp_normalized/presentation/modules/B5.svg) | [functional_block_connector_uart_header](../functional_block_connector_uart_header/README.md) | J6 |

[Cortex debug](oomp_normalized/presentation/classifications/connector_standard_programming_cortex_debug.svg) · [JTAG](oomp_normalized/presentation/classifications/interface_programming_jtag.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at c119ce450d](https://github.com/Misaka0x2730/RailLink/tree/c119ce450d1b288c6161bd9b2cdca6e969b49c87) · [Source manifest](../../config/part_details/oomp_project_github_misaka0x2730_rail_link_rail_link_adapter_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 5 footprints remain unmatched.

Original design from [Misaka0x2730/RailLink](https://github.com/Misaka0x2730/RailLink). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENCE](../../config/part_details/oomp_project_github_misaka0x2730_rail_link_rail_link_adapter_current/original/upstream/1-LICENCE) · [2-README.md](../../config/part_details/oomp_project_github_misaka0x2730_rail_link_rail_link_adapter_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A passive adapter distributes RailLink signals to several debug connector formats.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

5 blocks · 76 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the RXD and TDI mapping before using J6. A 20-pin connector does not imply all ETM pins are routed. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
