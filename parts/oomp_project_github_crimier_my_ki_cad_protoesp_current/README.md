# ESP8266/protoesp/protoesp

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_protoesp_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_protoesp_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **62 of 133 eligible references (46.6%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 126 other references. The PCB contains 228 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0603_18_pico_farad`](https://oom.lt/electronic_capacitor_0603_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C7, C8, C11, C12, C14, C15, C16, C17, C18, C19 | 13 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C9, C10, C13 | 4 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D0, D1, D2, D3, D4, D5, D6, D7, D9, D10, D13, D14, D15, D16 | 14 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D8 | 1 | [`electronic_diode_schottky_sod_123_ss14`](https://oom.lt/electronic_diode_schottky_sod_123_ss14) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1 | 1 | [`mechanical_mounting_hole_1_5_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_1_5_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R18, R20, R21, R23, R24, R27, R28, R29, R30 | 15 | [`electronic_resistor_0603_1800_ohm`](https://oom.lt/electronic_resistor_0603_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R8, R16, R19, R22, R25, R26 | 7 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R15 | 4 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U5 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| CN1 | EPINS_TOP | Connector_PinHeader_2.54mm:PinHeader_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN2 | EPINS_BOTTOM | Connector_PinHeader_2.54mm:PinHeader_1x08_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN3 | ESP_PROG | Connector_PinHeader_2.54mm:PinHeader_1x07_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN4 | EPINS_TOP_E | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN5 | EPINS_BOTTOM_E | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN6 | QWIIC | Connector_JST:JST_SH_BM04B-SRSS-TB_1x04-1MP_P1.00mm_Vertical | Component family was inferred, but package size was not. |
| CN10 | USB_CURSED | protoesp:USB_Combined | Component family was inferred, but package size was not. |
| CN11 | CH_SPI | Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| CN12 | CH_I2C | Connector_PinSocket_2.54mm:PinSocket_1x05_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| CN13 | CH341_PROG | Connector_PinHeader_2.54mm:PinHeader_1x07_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN14 | CH_PROG | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN20 | BATT | protoesp:JST_PH_S2B-PH-SM4-TB_02x2.00mm_Angled | Component family was inferred, but package size was not. |
| CN30 | BUTTON_CONN | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN31 | LDR_CONN | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN32 | RGB_CONN | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN33 | 595_CONN | Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN34 | 595_OUTS | Connector_PinSocket_2.54mm:PinSocket_1x10_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN35 | 595CHAIN_CONN | Connector_PinHeader_2.54mm:PinHeader_1x05_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN36 | E_I2C | Connector_PinSocket_2.54mm:PinSocket_1x05_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| CN37 | E_SPI | Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| CN38 | DRV_CONN | Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| CN39 | DRV | TerminalBlock:TerminalBlock_bornier-2_P5.08mm | Component family was inferred, but package size was not. |
| D11 | 1N4148 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D12 | LED_RGBA | LED_SMD:LED_RGB_1210 | The exact normalized component is not present in the OOMP parts directory. |
| H2 | ToolingHole | protoesp:JLCPCBToolingHole | Component family was inferred, but package size was not. |
| H3 | ToolingHole | protoesp:JLCPCBToolingHole | Component family was inferred, but package size was not. |
| H4 | MountingHole | protoesp:JLCPCBToolingHole | Component family was inferred, but package size was not. |
| J1 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J2 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J7 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J8 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J9 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J11 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J17 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J19 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| J22 | 0R | Resistor_SMD:R_0603_1608Metric | No supported OOMP component family could be inferred. |
| JP1 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP2 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP3 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP4 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP5 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP6 | F | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP7 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP8 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| JP9 | 0R | Resistor_SMD:R_0805_2012Metric | No supported OOMP component family could be inferred. |
| NT1 | Net-Tie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| NT2 | Net-Tie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| NT3 | Net-Tie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| NT6 | Net-Tie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| NT7 | Net-Tie_2 | NetTie:NetTie-2_SMD_Pad0.5mm | No supported OOMP component family could be inferred. |
| P1 | PROTO_SPACE | protoesp:PROTO_THT_SMD_FULL | No supported OOMP component family could be inferred. |
| Q1 | BC817 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | CJ2305 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | BC817 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | BC817 | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R9 | RGB_R_B | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| R10 | RGB_R_G | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| R11 | RGB_R_R | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| R17 | LDR07 | OptoDevice:R_LDR_5.1x4.3mm_P3.4mm_Vertical | Component family was inferred, but package size was not. |
| REF** | mouse_2sig_3mm | protoesp:mouse_2sig_3mm | Component family was inferred, but package size was not. |
| RN1 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| RN2 | R_Pack04 | Resistor_SMD:R_Array_Concave_4x0603 | Resistor pack requires a known package, four isolated resistor pairs, matching eight-pad layout and resistance. |
| SW1 | EN | Button_Switch_SMD:SW_SPST_SKQG_WithStem | No supported OOMP component family could be inferred. |
| SW2 | BUTTON | Button_Switch_SMD:SW_SPST_SKQG_WithStem | No supported OOMP component family could be inferred. |
| SW3 | GP0 | Button_Switch_SMD:SW_SPST_SKQG_WithStem | No supported OOMP component family could be inferred. |
| U1 | CH341 | protoesp:SOIC-28W_SOIC16_CH34x_Combined | No supported OOMP component family could be inferred. |
| U2 | AP1117-33 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U3 | LTH7R | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U4 | 74HC595 | Package_SO:SOP-16_4.55x10.3mm_P1.27mm | No supported OOMP component family could be inferred. |
| U6 | ESP32-WROOM-32 | RF_Module:ESP32-WROOM-32 | No supported OOMP component family could be inferred. |
| Y1 | 12MHz | Crystal:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CRImier/MyKiCad)
