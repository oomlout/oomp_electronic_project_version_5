# BPI-AddOn/BPI-AddOn

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_gbert_misc_bpi_add_on_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_gbert_misc_bpi_add_on_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 94 eligible references (24.5%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 36 other references. The PCB contains 112 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C4 | 1 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C9 | 2 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_47_pico_farad`](https://oom.lt/electronic_capacitor_0805_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D3 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12 | 2 | [`electronic_resistor_0805_0_ohm`](https://oom.lt/electronic_resistor_0805_0_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_1206_120_ohm`](https://oom.lt/electronic_resistor_1206_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0805_27_ohm`](https://oom.lt/electronic_resistor_0805_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R11 | 2 | [`electronic_resistor_0805_220_ohm`](https://oom.lt/electronic_resistor_0805_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R15, R16, R17, R18, R19, R20, R21, R22 | 8 | [`electronic_resistor_0805_4700_ohm`](https://oom.lt/electronic_resistor_0805_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 680pF | w_capacitors:cnp_3mm_disc | Component family was inferred, but package size was not. |
| C2 | 100uF | w_capacitors:CP_5x11mm | Component family was inferred, but package size was not. |
| C3 | 100uF | w_capacitors:CP_5x11mm | Component family was inferred, but package size was not. |
| CON1 | BARREL_JACK | w_conn_misc:dc_socket | No supported OOMP component family could be inferred. |
| D1 | D_Schottky | Diodes_ThroughHole:Diode_DO-35_SOD27_Horizontal_RM10 | Component family was inferred, but package size was not. |
| D4 | LED | LEDs:LED-5MM | Component family was inferred, but package size was not. |
| D5 | LED | LEDs:LED-5MM | Component family was inferred, but package size was not. |
| DCDC1 | DCDC-Conevrter | 78xx:DCDC | Component family was inferred, but package size was not. |
| E05 | abortedge | maerklin:abortedge | Component family was inferred, but package size was not. |
| F1 | Polyfuse | w_capacitors:cnp_6mm_disc | Component family was inferred, but package size was not. |
| F2 | Polyfuse | w_capacitors:cnp_6mm_disc | Component family was inferred, but package size was not. |
| Fe1 | Ferrit | Resistors_SMD:R_0805_HandSoldering | No supported OOMP component family could be inferred. |
| J1 | RJ45 | w_conn_pc:megb8-8 | Component family was inferred, but package size was not. |
| J2 | RJ45 | w_conn_pc:megb8-8 | Component family was inferred, but package size was not. |
| J3 | RJ45 | w_conn_pc:megb8-8 | Component family was inferred, but package size was not. |
| J4 | Grove | w_conn_jst-ph:grove-straight | Component family was inferred, but package size was not. |
| J5 | JST ZH | BPI-AddOn:B4B-ZR | Component family was inferred, but package size was not. |
| JP1 | Jumper_2_Open | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| L1 | 68uH | Inductors_NEOSID:Neosid_Inductor_Sd14 | Component family was inferred, but package size was not. |
| P1 | DIN10-1 | maerklin:minidin-10 | No supported OOMP component family could be inferred. |
| P2 | DIN10-2 | maerklin:minidin-10 | No supported OOMP component family could be inferred. |
| P3 | DIN10-3 | maerklin:minidin-10 | No supported OOMP component family could be inferred. |
| P4 | DIN10-4 | maerklin:minidin-10 | No supported OOMP component family could be inferred. |
| P5 | DIN10-5 | maerklin:minidin-10 | No supported OOMP component family could be inferred. |
| P6 | DIN7-1 | maerklin:minidin-7 | No supported OOMP component family could be inferred. |
| P7 | DIN7-2 | maerklin:minidin-7 | No supported OOMP component family could be inferred. |
| P8 | DIN7-3 | maerklin:minidin-7 | No supported OOMP component family could be inferred. |
| P9 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P10 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P11 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05 | No supported OOMP component family could be inferred. |
| P12 | CONN_01X05 | w_conn_pt-1,5:pt_1,5-5-3,5-h | No supported OOMP component family could be inferred. |
| P13 | CONN_01X08 | Pin_Headers:Pin_Header_Straight_1x08 | No supported OOMP component family could be inferred. |
| P14 | CONN_02X11 | Pin_Headers:Pin_Header_Straight_2x11 | No supported OOMP component family could be inferred. |
| P15 | CONN_02X11 | w_conn_ftsh:ftsh-2211-01-l-dv | No supported OOMP component family could be inferred. |
| P16 | USB_B | w_conn_pc:conn_usb_B | No supported OOMP component family could be inferred. |
| P17 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05 | No supported OOMP component family could be inferred. |
| P18 | CONN_01X05 | Pin_Headers:Pin_Header_Straight_1x05 | No supported OOMP component family could be inferred. |
| P19 | V | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P20 | - + | w_conn_pt-1,5:pt_1,5-2-3,5-h | No supported OOMP component family could be inferred. |
| P21 | USB_OTG | w_conn_pc:conn_usb_B_mini_smd | No supported OOMP component family could be inferred. |
| P22 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P23 | CONN_01X06 | w_conn_pt-1,5:pt_1,5-6-3,5-h | No supported OOMP component family could be inferred. |
| P24 | CONN_02X02 | Pin_Headers:Pin_Header_Straight_2x02 | No supported OOMP component family could be inferred. |
| P25 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P26 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P27 | CONN_01X04 | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P28 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P29 | CONN_01X01 | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| P30 | CONN_01X04 | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P31 | CONN_01X04 | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P32 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| Q1 | BS170 | w_to:to92_3_flat | Component family was inferred, but package size was not. |
| Q2 | BS170 | w_to:to92_3_flat | Component family was inferred, but package size was not. |
| Q3 | BS170 | w_to:to92_3_flat | Component family was inferred, but package size was not. |
| Q4 | BS170 | w_to:to92_3_flat | Component family was inferred, but package size was not. |
| R3 | 120 | w_pth_resistors:RC05 | Component family was inferred, but package size was not. |
| R4 | R | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R5 | R | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R6 | 1k | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R7 | 11k | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R13 | 8k2 | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R14 | 10k | w_pth_resistors:RC05 | Component family was inferred, but package size was not. |
| R23 | R | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R24 | R | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| R25 | R | w_pth_resistors:RC03 | Component family was inferred, but package size was not. |
| REF1 | 1pin | Connect:1pin | No supported OOMP component family could be inferred. |
| REF2 | 1pin | Connect:1pin | No supported OOMP component family could be inferred. |
| REF3 | 1pin | Connect:1pin | No supported OOMP component family could be inferred. |
| REF4 | 1pin | Connect:1pin | No supported OOMP component family could be inferred. |
| U1 | MC34063 | w_smd_dil:so-8 | No supported OOMP component family could be inferred. |
| U2 | FT230XS | w_smd_dil:ssop-16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/GBert/misc)
