# kicad/gd32f303/swindle_gd32f303_revE/lnBMP_stm32

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mean00_swindle_ln_bmp_stm32_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mean00_swindle_ln_bmp_stm32_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 35 eligible references (51.4%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 50 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5, C6, C7, C9 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_10_pico_farad`](https://oom.lt/electronic_capacitor_0603_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_1200_ohm`](https://oom.lt/electronic_resistor_0603_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| 3/3/GND/GND | PinSocket_1x04_P1.00mm_Vertical | Connector_PinSocket_1.00mm:PinSocket_1x04_P1.00mm_Vertical | No supported OOMP component family could be inferred. |
| board_only_8bc17440 | PinSocket_1x03_P1.00mm_Vertical | Connector_PinSocket_1.00mm:PinSocket_1x03_P1.00mm_Vertical | No supported OOMP component family could be inferred. |
| BOT1 | SW1 | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | No supported OOMP component family could be inferred. |
| C8 | C_Polarized | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| DFU1 | SW_DIP_x01 | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | Component family was inferred, but package size was not. |
| J1 | Debug port | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J2 | USB_C_Receptacle | Connector_USB:USB_C_Receptacle_Palconn_UTC16-G | Component family was inferred, but package size was not. |
| J3 | Debug port | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J5 | Conn_ARM_JTAG_SWD_10 | Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD | Component family was inferred, but package size was not. |
| PA4567 | PinSocket_1x04_P1.00mm_Vertical | Connector_PinSocket_1.00mm:PinSocket_1x04_P1.00mm_Vertical | No supported OOMP component family could be inferred. |
| PB567 | PinSocket_1x03_P1.00mm_Vertical | Connector_PinSocket_1.00mm:PinSocket_1x03_P1.00mm_Vertical | No supported OOMP component family could be inferred. |
| RST1 | SW2 | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | Component family was inferred, but package size was not. |
| Rxx | R_Small | Resistor_SMD:R_0603_1608Metric | The component value could not be normalized into an OOMP ID. |
| U1 | STM32F103CBTx | Package_QFP:LQFP-48_7x7mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | LM1117-3.3 | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| x2 | PinSocket_1x03_P1.00mm_Vertical | Connector_PinSocket_1.00mm:PinSocket_1x03_P1.00mm_Vertical | No supported OOMP component family could be inferred. |
| Y1 | Crystal | Crystal:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mean00/swindle)
