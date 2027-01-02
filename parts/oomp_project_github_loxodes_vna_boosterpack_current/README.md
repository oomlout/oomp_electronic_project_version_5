# breakouts/boosterpack/boosterpack

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_boosterpack_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_loxodes_vna_boosterpack_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 24 eligible references (4.2%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 42 other references. The PCB contains 24 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_0603`](https://oom.lt/electronic_led_0603) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| P1 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P2 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X02 | Terminal_Blocks:TerminalBlock_Pheonix_PT-3.5mm_2pol | No supported OOMP component family could be inferred. |
| P4 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P5 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P7 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P8 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P9 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P10 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05 | No supported OOMP component family could be inferred. |
| P11 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05 | No supported OOMP component family could be inferred. |
| P12 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P13 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P14 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P15 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P16 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P17 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| R1 | R_Small | Resistors_SMD:R_0603 | The component value could not be normalized into an OOMP ID. |
| U1 | boosterpack_ti | vna_footprints:ti_booster40 | No supported OOMP component family could be inferred. |
| U2 | CONN_SMA | vna_footprints:732512200_SMA | No supported OOMP component family could be inferred. |
| U3 | CONN_SMA | vna_footprints:732512200_SMA | No supported OOMP component family could be inferred. |
| U4 | CONN_SMA | vna_footprints:732512200_SMA | No supported OOMP component family could be inferred. |
| U5 | CONN_SMA | vna_footprints:732512200_SMA | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/loxodes/vna)
