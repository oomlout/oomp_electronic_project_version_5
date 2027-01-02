# FPGA Cards/CPLD-MAX5-100/CPLD-MAX5-100

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_cpld_max5_100_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_cpld_max5_100_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 55 eligible references (45.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C5, C6, C8, C9, C10, C11, C12, C13, C14, C15, C16, C17, C18, C19, C20, C21, C22, C23, C24, C25 | 22 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C7 | 2 | [`electronic_capacitor_1206_47_micro_farad`](https://oom.lt/electronic_capacitor_1206_47_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | JTAG-10 | Pin_Headers:Pin_Header_Straight_2x05 | Component family was inferred, but package size was not. |
| J2 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | Component family was inferred, but package size was not. |
| J3 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | Component family was inferred, but package size was not. |
| MTG1 | CONN_01X01 | dougsLib:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | CONN_01X01 | dougsLib:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | CONN_01X01 | dougsLib:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG4 | CONN_01X01 | dougsLib:MTG-6-32 | No supported OOMP component family could be inferred. |
| P1 | CONN_01X02 | dougsLib:TB2-5MM | No supported OOMP component family could be inferred. |
| P2 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P4 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P5 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P7 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P8 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| P9 | CONN_01X10 | Pin_Headers:Pin_Header_Straight_2x05 | No supported OOMP component family could be inferred. |
| TP1 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| TP2 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| TP3 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| U1 | AP1117-3.3V | SMD_Packages:SOT-223 | No supported OOMP component family could be inferred. |
| U3 | AP1117-1.8V | SMD_Packages:SOT-223 | No supported OOMP component family could be inferred. |
| U4 | 5M160ZT100 | Housings_QFP:TQFP-100_14x14mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U5 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U6 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U7 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U8 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U9 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U10 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U11 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |
| U12 | TXS0108 | dougsLib:SOG20 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
