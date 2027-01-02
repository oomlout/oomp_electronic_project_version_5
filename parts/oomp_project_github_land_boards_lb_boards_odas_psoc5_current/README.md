# ODAS Cards/ODAS-PSOC5/Rev X4/ODAS-PSOC5

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_odas_psoc5_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_odas_psoc5_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **24 of 47 eligible references (51.1%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 32 other references. The PCB contains 48 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C9, C12, C13, C14, C15, C16 | 12 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C11 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| DS1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| F1, F2 | 2 | [`electronic_fuse_1206_resettable`](https://oom.lt/electronic_fuse_1206_resettable) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4 | 3 | [`electronic_resistor_0805_3900_ohm`](https://oom.lt/electronic_resistor_0805_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0805_120_ohm`](https://oom.lt/electronic_resistor_0805_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0805_22_ohm`](https://oom.lt/electronic_resistor_0805_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C7 | C | Capacitors_SMD:C_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C10 | C | Capacitors_SMD:C_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| H1 | CONN_01X04 | Pin_Headers:Pin_Header_Angled_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| H2 | CONN_2 | Pin_Headers:Pin_Header_Straight_2x01 | No supported OOMP component family could be inferred. |
| H3 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| H4 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| J1 | DCJ0202 | dougsLib:JACK_3.5MM | No supported OOMP component family could be inferred. |
| J2 | USB-MICRO-B | DougsNewMods:USB_Micro-B-Wellco-SMT | No supported OOMP component family could be inferred. |
| MTG1 | CONN_1 | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG2 | CONN_1 | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG3 | CONN_1 | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| MTG4 | CONN_1 | LandBoards_MountHoles:MTG-6-32 | No supported OOMP component family could be inferred. |
| P1 | CONN_01X40 | Pin_Headers:Pin_Header_Angled_2x20 | Component family was inferred, but package size was not. |
| P2 | CONN_01X04 | Pin_Headers:Pin_Header_Angled_1x04 | Component family was inferred, but package size was not. |
| P3 | CONN_02X02 | Pin_Headers:Pin_Header_Straight_2x02 | No supported OOMP component family could be inferred. |
| P4 | CONN_01X06 | Pin_Headers:Pin_Header_Angled_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| TEST | COUPON | REV_BLOCK | No supported OOMP component family could be inferred. |
| TEST1 | COUPON | LandBoards_Marking:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | CAT24C32WI-GT3 | dougsLib:SO8E-wider | No supported OOMP component family could be inferred. |
| U2 | CY8C5267AXI-LP051 | Housings_QFP:TQFP-100_14x14mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| U3 | AZ1117-5.0 | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U4 | AZ1117-3.3 | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| Y1 | Crystal_Small | Crystals:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
