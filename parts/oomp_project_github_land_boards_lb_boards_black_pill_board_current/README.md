# Arduino Cards/Black-Pill-Hub/Black-Pill-Board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_black_pill_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_black_pill_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 56 eligible references (42.9%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 55 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4, C5, C6 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_1206_10_micro_farad`](https://oom.lt/electronic_capacitor_1206_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R7, R10, R13, R16, R17, R18 | 8 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5, R6, R8, R9, R11, R12, R14, R15 | 10 | [`electronic_resistor_0805_2200_ohm`](https://oom.lt/electronic_resistor_0805_2200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| H2 | HEADER_T | LandBoards_Conns:Header-T | No supported OOMP component family could be inferred. |
| H3 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| H4 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| H5 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| H6 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| H9 | CONN_02X03 | Pin_Headers:Pin_Header_Straight_2x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| J1 | DCJ0202 | LandBoards_Conns:DCJ-NEW | No supported OOMP component family could be inferred. |
| J4 | CONN_01X02 | LandBoards_Conns:TB2-5MM | Component family was inferred, but package size was not. |
| J7 | Conn_01x04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| MTG1 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG4 | MTG_HOLE | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| P1 | Conn_02x04_Odd_Even | Connector_PinHeader_2.54mm:PinHeader_2x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| P2 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | FTDI_Module | LandBoards_Conns:FTDI-Module | No supported OOMP component family could be inferred. |
| P4 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P5 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P6 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P7 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P8 | Conn_02x03_Odd_Even | Pin_Headers:Pin_Header_Straight_2x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P11 | CONN_02X16 | Pin_Headers:Pin_Header_Straight_2x16_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P12 | CONN_01X16 | Pin_Headers:Pin_Header_Straight_1x16_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P13 | CONN_01X18 | Pin_Headers:Pin_Header_Straight_1x18_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P14 | CONN_02X18 | Pin_Headers:Pin_Header_Straight_2x18_Pitch2.54mm | No supported OOMP component family could be inferred. |
| SW1 | SW_Push | Buttons_Switches_THT:SW_PUSH_6mm_h8.5mm | No supported OOMP component family could be inferred. |
| SW2 | SW_SPDT | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | No supported OOMP component family could be inferred. |
| TEST | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| TEST1 | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | Black-Pill | Package_DIP:DIP-40_W15.24mm_LongPads | No supported OOMP component family could be inferred. |
| U2 | AP1117 | LandBoards_SMD_Packages:SOT223 | No supported OOMP component family could be inferred. |
| U3 | PCA9544A | Housings_SSOP:TSSOP-20_4.4x6.5mm_Pitch0.65mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
