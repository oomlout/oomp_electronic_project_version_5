# KiCad_PCB_Files/Kicad Project/Arduino_Spot_Welder

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaeptn_balu_arduino_spot_welder_v3_arduino_spot_welder_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_kaeptn_balu_arduino_spot_welder_v3_arduino_spot_welder_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 56 eligible references (12.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 20 other references. The PCB contains 71 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R11 | 1 | [`electronic_resistor_1206_3300_ohm`](https://oom.lt/electronic_resistor_1206_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R15, R16 | 5 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 0.1µF | Capacitors_SMD:C_1210_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 1µF | Capacitors_ThroughHole:C_Disc_D7.5mm_W5.0mm_P5.00mm | Component family was inferred, but package size was not. |
| C3 | 10nF | Capacitors_SMD:C_1210_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C4 | 10nF | Capacitors_SMD:C_1210_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C5 | 470µF | Capacitors_SMD:CP_Elec_10x10 | Component family was inferred, but package size was not. |
| C6 | 10nF | Capacitors_SMD:C_1210_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| D1 | D | Diodes_SMD:D_SMA_Handsoldering | Component family was inferred, but package size was not. |
| D3 | ZENER | Diodes_SMD:D_MiniMELF_Handsoldering | Component family was inferred, but package size was not. |
| D4 | D_Schottky_BAV99 | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D_M1 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M2 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M3 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M4 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M5 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M6 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M7 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| D_M8 | TVS-SMAJ13A-13-F | Diodes_SMD:D_SMA | Component family was inferred, but package size was not. |
| ENC1 | Bourns_PEC11L | Rotary-Encoders:ALPS_STEC12E08 | No supported OOMP component family could be inferred. |
| Foot_Switch1 | CONN_01X02 | Connectors_Molex:Molex_KK-6410-02_02x2.54mm_Straight | No supported OOMP component family could be inferred. |
| Mosfet_CTRL1 | CONN_01X08 | pots_own:Pin_Header_Straight_1x08_Pitch2.54mm_Large_Pads | No supported OOMP component family could be inferred. |
| Mosfet_CTRL2 | CONN_01X08 | pots_own:Pin_Header_Straight_1x08_Pitch2.54mm_Large_Pads | No supported OOMP component family could be inferred. |
| P1 | MCP1407 | Housings_DIP:DIP-8_W7.62mm_Socket_LongPads | No supported OOMP component family could be inferred. |
| P2 | GND_con | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | AutoPulse | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P4 | GND_con | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P5 | AutoPulse | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P6 | OLED_Display | OLED_SSD1306:OLED_SSD1306_128x64 | Component family was inferred, but package size was not. |
| Q1 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q2 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q3 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q4 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q5 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q6 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q7 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| Q8 | IRFB_7430 | pots_own:TO-220__long_Neutral123_Horizontal_LargePads | Component family was inferred, but package size was not. |
| R1 | 150 | Resistors_SMD:R_2512_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R2 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 30 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 620 | Resistors_SMD:R_1206_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| TVS1 | 5.0SMDJ13A | Diodes_SMD:D_SMC_Handsoldering | No supported OOMP component family could be inferred. |
| U1 | arduino_nano | Arduino Nano | No supported OOMP component family could be inferred. |
| W1 | GND | Wire_Pads:SolderWirePad_single_1mmDrill | No supported OOMP component family could be inferred. |
| W2 | 12V | Wire_Pads:SolderWirePad_single_1mmDrill | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/KaeptnBalu/Arduino_Spot_Welder_V3)
