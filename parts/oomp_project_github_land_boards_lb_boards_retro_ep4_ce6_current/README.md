# FPGA Cards/RETRO-EP4CE6/RETRO-EP4CE6

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_retro_ep4_ce6_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_retro_ep4_ce6_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **14 of 36 eligible references (38.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5 | 3 | [`electronic_resistor_0805_680_ohm`](https://oom.lt/electronic_resistor_0805_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R6 | 3 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R9, R10 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CON1 | SD_Card-conn | LandBoards_Conns:SD_CARD | No supported OOMP component family could be inferred. |
| H1 | Conn_01x02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| J1 | DCJ0202 | LandBoards_Conns:DCJ-NEW | No supported OOMP component family could be inferred. |
| J2 | Conn_01x04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| MTG1 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG9 | MTG_HOLE | Mounting_Holes:MountingHole_4.3mm_M4 | Component family was inferred, but package size was not. |
| MTG10 | MTG_HOLE | Mounting_Holes:MountingHole_4.3mm_M4 | Component family was inferred, but package size was not. |
| MTG13 | MTG_HOLE | Mounting_Holes:MountingHole_4.3mm_M4 | Component family was inferred, but package size was not. |
| MTG15 | MTG_HOLE | Mounting_Holes:MountingHole_4.3mm_M4 | Component family was inferred, but package size was not. |
| MTG?1 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| P1 | CONN_02X22 | Pin_Headers:Pin_Header_Straight_2x22_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P2 | CONN_02X22 | Pin_Headers:Pin_Header_Straight_2x22_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | Conn_02x13_Odd_Even | Pin_Headers:Pin_Header_Straight_2x13_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P4 | Conn_02x12_Odd_Even | Pin_Headers:Pin_Header_Straight_2x12_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P9 | VGA | LandBoards_Conns:DB_15F-VGA-fixed | No supported OOMP component family could be inferred. |
| P10 | CONN_6 | LandBoards_Conns:Connector_Mini-DIN_Female_6Pin_2rows | No supported OOMP component family could be inferred. |
| P11 | CONN_6 | LandBoards_Conns:Connector_Mini-DIN_Female_6Pin_2rows | No supported OOMP component family could be inferred. |
| U1 | AP1117 | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U2 | IS61WV5128EDBLL-10TLI | Package_SO:TSOP-II-44_10.16x18.41mm_P0.8mm | No supported OOMP component family could be inferred. |
| U3 | FTDI_Module | LandBoards_Conns:FTDI-Module | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
