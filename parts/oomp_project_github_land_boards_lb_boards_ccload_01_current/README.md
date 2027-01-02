# Power Cards/CCLOAD-01/Rev-X1/CCLOAD-01

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_ccload_01_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_land_boards_lb_boards_ccload_01_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 32 eligible references (37.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C7 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C6 | 2 | [`electronic_capacitor_1210_10_micro_farad`](https://oom.lt/electronic_capacitor_1210_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R6, R7, R8 | 5 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_100_ohm`](https://oom.lt/electronic_resistor_0805_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_2512_0_05_ohm`](https://oom.lt/electronic_resistor_2512_0_05_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 0.1 | Capacitors_SMD:C_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| COUP2 | COUPON | DougsNewMods:TEST_BLK-REAR | Component family was inferred, but package size was not. |
| J1 | DCJ0202 | DougsNewMods:DCJ-NEW | No supported OOMP component family could be inferred. |
| MTG1 | COUPON | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG2 | COUPON | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG3 | COUPON | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| MTG4 | COUPON | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| P1 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P2 | CONN_01X01 | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X01 | dougsLib:MTG-4-40 | No supported OOMP component family could be inferred. |
| P6 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P7 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| Q1 | BTS117 | TO_SOT_Packages_THT:TO-220_Neutral123_Vertical | Component family was inferred, but package size was not. |
| R2 | 90.9K | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 162K | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| RV2 | 1K | DougsNewMods:TC33X-POT | PCB pad count or mounting type conflicts with the inferred part. |
| TEST | COUPON | DougsNewMods:TEST_BLK-REAR | No supported OOMP component family could be inferred. |
| U1 | LM324AN | Housings_SOIC:SOIC-14_3.9x8.7mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U2 | MCP6002 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | LM2936MP | TO_SOT_Packages_SMD:SOT-223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/land-boards/lb-boards)
