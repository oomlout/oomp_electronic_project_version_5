# Electronics/MainBoard/MainBoard

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lzrtag_lzrtag_main_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lzrtag_lzrtag_main_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 29 eligible references (3.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 30 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_470_ohm`](https://oom.lt/electronic_resistor_0603_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BT1 | Battery | Connectors_JST:JST_PH_B2B-PH-K_02x2.00mm_Straight | No supported OOMP component family could be inferred. |
| C1 | C_Small | Capacitors_SMD:C_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C2 | C_Small | Capacitors_SMD:C_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C4 | 22uF | Capacitors_SMD:CP_Elec_5x5.3 | Component family was inferred, but package size was not. |
| D1 | LED | LEDs:LED_D3.0mm_Horizontal_O1.27mm_Z10.0mm | Component family was inferred, but package size was not. |
| D2 | LED_RCBG | LEDs:LED_D5.0mm-4 | Component family was inferred, but package size was not. |
| D4 | LED_RGBA | LEDs:LED_Cree-PLCC4_3.2x2.8mm_CCW | Component family was inferred, but package size was not. |
| D5 | LED_RGBA | LEDs:LED_Cree-PLCC4_3.2x2.8mm_CCW | Component family was inferred, but package size was not. |
| J1 | CONN_02X04 | Pin_Headers:Pin_Header_Straight_2x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | DB9_Female | Connectors_DSub:DSUB-9_Female_Horizontal_Pitch2.77x2.84mm_EdgePinOffset4.94mm_Housed_MountingHolesOffset7.48mm | No supported OOMP component family could be inferred. |
| M1 | Vibr_Motor | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | 2N 2222A | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | 2N 2222A | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q3 | 2N 2222A | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q4 | 2N 2222A | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q5 | 2N 2222A | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| QRZ1 | 4MHz | Crystals:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |
| R6 | 1MΩ | Resistors_SMD:R_0603_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R9 | RST | Resistors_SMD:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R11 | RST | Resistors_SMD:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| RN1 | 220Ω | Resistors_SMD:R_Array_Convex_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | 220Ω | Resistors_SMD:R_Array_Convex_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN3 | 220Ω | Resistors_SMD:R_Array_Convex_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| SP1 | SPEAKER | Buzzers_Beepers:Buzzer_15x7.5RM7.6 | No supported OOMP component family could be inferred. |
| SPI1 | CONN_02X03 | Pin_Headers:Pin_Header_Straight_2x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| SW1 | SW_PUSH | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | No supported OOMP component family could be inferred. |
| SW2 | SPST | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| U1 | ATMEGA168PA-AU | Housings_QFP:TQFP-32_7x7mm_Pitch0.8mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/lzrtag/LZRTag)
