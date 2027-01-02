# Other_projects/Zerophone-PCB/back_pcb/back_prototype

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_libresmartphone_libresmartphone_back_prototype_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_libresmartphone_libresmartphone_back_prototype_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **28 of 79 eligible references (35.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 75 other references. The PCB contains 86 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C5, C6, C8, C13, C14, C15, C25 | 9 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C16, C17, C18, C19, C20, C21 | 6 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C22, C23, C24 | 3 | [`electronic_capacitor_0603_33_pico_farad`](https://oom.lt/electronic_capacitor_0603_33_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R10, R11 | 6 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | 100uF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-B_EIA-3528-21_Hand | Component family was inferred, but package size was not. |
| C4 | 100uF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-B_EIA-3528-21_Hand | Component family was inferred, but package size was not. |
| C7 | 100uF | Capacitors_Tantalum_SMD:CP_Tantalum_Case-B_EIA-3528-21_Hand | Component family was inferred, but package size was not. |
| D3 | Led_RGB_CA_CC | footprints:RGB_5050 | The exact normalized component is not present in the OOMP parts directory. |
| JP1 | JUMPER | Connect:GS2 | No supported OOMP component family could be inferred. |
| JP2 | JUMPER | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| JP3 | A0 | common-footprints:GS3_SMALL | No supported OOMP component family could be inferred. |
| JP4 | A1 | common-footprints:GS3_SMALL | No supported OOMP component family could be inferred. |
| JP5 | JUMPER | Connect:GS2 | No supported OOMP component family could be inferred. |
| JP6 | A2 | common-footprints:GS3_SMALL | No supported OOMP component family could be inferred. |
| JP7 | Jumper_NC_Small | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| JP8 | A2 | common-footprints:GS3_SMALL | No supported OOMP component family could be inferred. |
| JP9 | Jumper_NC_Small | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| JP10 | Jumper_NC_Small | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| JP11 | JUMPER | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| JP12 | JUMPER | common-footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| P1 | EXPANSION_LEFT | Pin_Headers:Pin_Header_Angled_1x13_Pitch2.54mm | Component family was inferred, but package size was not. |
| P2 | EXPANSION_BOTTOM | Pin_Headers:Pin_Header_Angled_1x05_Pitch2.54mm | Component family was inferred, but package size was not. |
| P3 | EXPANSION_TOP | Pin_Headers:Pin_Header_Angled_1x05_Pitch2.54mm | Component family was inferred, but package size was not. |
| P4 | USB_A | footprints:USB_A | No supported OOMP component family could be inferred. |
| P5 | AUDIO_CONN | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P6 | ATMEGA_HEADER | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P7 | EXPANSION_BOTTOM2 | Pin_Headers:Pin_Header_Angled_1x03_Pitch2.54mm | Component family was inferred, but package size was not. |
| P8 | JST | footprints:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| P9 | USB_A | footprints:USB_A | No supported OOMP component family could be inferred. |
| P10 | CONN_01X08 | Pin_Headers:Pin_Header_Straight_1x08_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | IRLML6401 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q2 | IRLML6401 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| Q4 | IRLML6401 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| SW1 | SW_PUSH | footprints:SW_SPST_EVQPE1 | No supported OOMP component family could be inferred. |
| U1 | PI ZERO | common-footprints:pi0outline | No supported OOMP component family could be inferred. |
| U2 | SIM800_BREAKOUT | footprints:SIM800_BREAKOUT | No supported OOMP component family could be inferred. |
| U3 | MCP23017 | Housings_SOIC:SOIC-28W_7.5x17.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U4 | TP4056_BREAKOUT | footprints:TP4056_BREAKOUT | No supported OOMP component family could be inferred. |
| U5 | RTC | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U6 | DC_DC_BREAKOUT | footprints:DC-DC-BREAKOUT | No supported OOMP component family could be inferred. |
| W1 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W2 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W3 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W4 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W6 | GND | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W9 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W10 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W13 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W14 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W15 | RTC_BAT | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W25 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W26 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W27 | ATMEGA_VCC | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W29 | TEST_1P | Measurement_Points:Measurement_Point_Square-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| Y1 | 32.768Hz | Crystals:Crystal_SMD_G8-2pin_3.2x1.5mm_HandSoldering | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/libresmartphone/libresmartphone)
