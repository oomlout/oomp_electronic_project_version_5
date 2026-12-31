# KiCAD_PCB_Files/KiCAD_Project/Arduino_Spot_Welder

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaeptn_balu_arduino_spot_welder_v4_arduino_spot_welder_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaeptn_balu_arduino_spot_welder_v4_arduino_spot_welder_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 56 eligible references (28.6%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 67 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7 | 4 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R7, R11 | 7 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R8, R9 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0805_3300_ohm`](https://oom.lt/electronic_resistor_0805_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 1µF | Capacitors_ThroughHole:C_Disc_D7.5mm_W5.0mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 470µF | Capacitors_SMD:CP_Elec_10x10 | Component family was inferred, but package size was not. |
| C4 | 470µF | Capacitors_SMD:CP_Elec_10x10 | Component family was inferred, but package size was not. |
| D1 | D | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D2 | D_Schottky_BAV99 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | ZENER | Diodes_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D4 | D_Schottky_BAV99 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| ENC1 | Bourns_PEC11L | Rotary-Encoders:ALPS_STEC12E08 | No supported OOMP component family could be inferred. |
| Foot_Switch1 | CONN_01X02 | Connectors_Molex:Molex_KK-6410-02_02x2.54mm_Straight | No supported OOMP component family could be inferred. |
| Mosfet_CTRL1 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Mosfet_CTRL2 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | No supported OOMP component family could be inferred. |
| NTC1 | 10k | Resistors_SMD:R_0805_HandSoldering | No supported OOMP component family could be inferred. |
| P1 | V IN | pots_own:Terminal_Block_2P_3.5mm | No supported OOMP component family could be inferred. |
| P2 | MCP1407 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| P3 | OLED_Display | OLED_SSD1306:OLED_SSD1306_128x64 | Component family was inferred, but package size was not. |
| P4 | GND_con | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P5 | AutoPulse | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P6 | GND_con | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P7 | AutoPulse | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | MMBT3904-7-F | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R10 | 620 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R14 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R15 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R16 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R17 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R18 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| SP1 | SPEAKER | pots_own:Buzzer_PS1240P02BT | No supported OOMP component family could be inferred. |
| T1 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| T2 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| T3 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| T4 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| T5 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| T6 | IRFS7430TRL7PP | TO_SOT_Packages_SMD:TO-263-6 | No supported OOMP component family could be inferred. |
| TVS1 | SMAJ13A | Diodes_SMD:D_SMA | No supported OOMP component family could be inferred. |
| TVS2 | SMAJ13A | Diodes_SMD:D_SMA | No supported OOMP component family could be inferred. |
| TVS3 | SLD8S14A | pots_own:SMTO-263 | No supported OOMP component family could be inferred. |
| TVS4 | SLD8S14A | pots_own:SMTO-263 | No supported OOMP component family could be inferred. |
| TVS5 | SLD8S14A | pots_own:SMTO-263 | No supported OOMP component family could be inferred. |
| U1 | arduino_nano | arduino:arduino_mini | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/KaeptnBalu/Arduino_Spot_Welder_V4)
