# Opto Cards/OptoUSB/Rev-X3/OptoUSB

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_opto_usb_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_opto_usb_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 36 eligible references (52.8%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 36 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_270_ohm`](https://oom.lt/electronic_resistor_0805_270_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R13, R14 | 4 | [`electronic_resistor_0805_150_ohm`](https://oom.lt/electronic_resistor_0805_150_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R7, R10, R12 | 4 | [`electronic_resistor_0805_1200_ohm`](https://oom.lt/electronic_resistor_0805_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9, R11 | 4 | [`electronic_resistor_0805_20000_ohm`](https://oom.lt/electronic_resistor_0805_20000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R16 | 2 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H1 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| H2 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| J1 | USB-B | LandBoards_Conns:USB-B-MINI | No supported OOMP component family could be inferred. |
| J2 | CONN_4 | Pin_Headers:Pin_Header_Angled_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J3 | FTDI-Slave | Connector_PinHeader_2.54mm:PinHeader_1x06_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| MTG1 | CONN_1 | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG2 | CONN_1 | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG3 | CONN_1 | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG4 | CONN_1 | LandBoards_MountHoles:MTG-4-40 | No supported OOMP component family could be inferred. |
| Q1 | Q_NPN_BEC | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | Q_NPN_BEC | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| U1 | FT230XS | Housings_SSOP:SSOP-16_4.4x5.2mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| U2 | 4N25 | Housings_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |
| U3 | 4N25 | Housings_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |
| U4 | 4N25 | Housings_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |
| U5 | 4N25 | Housings_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |
| U6 | 74HC14 | Housings_SOIC:SOIC-14_3.9x8.7mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
