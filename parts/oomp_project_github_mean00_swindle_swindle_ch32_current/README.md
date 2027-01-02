# kicad/ch32v3x/swindle_revJ/swindle_ch32_revJ

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mean00_swindle_swindle_ch32_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mean00_swindle_swindle_ch32_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 39 eligible references (51.3%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 63 other references. The PCB contains 65 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C5, C6, C7, C8, C9, C10, C11 | 8 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J2 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R5 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R6 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 100u | Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| C12 | 100u | Capacitor_SMD:C_1206_3216Metric_Pad1.33x1.80mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| J1 | jtag | Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J2_DFU1 | con2 | Connector_PinHeader_1.27mm:PinHeader_1x02_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Dbg | Connector_PinSocket_1.27mm:PinSocket_1x05_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J4 | USB | Connector_USB:USB_C_Receptacle_Palconn_UTC16-G | Component family was inferred, but package size was not. |
| J5 | Debug port | Connector_JST:JST_XH_B5B-XH-A_1x05_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J6 | Debug port | Connector_PinSocket_1.27mm:PinSocket_1x05_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J7 | Conn_01x03_Pin | Connector_PinSocket_1.27mm:PinSocket_1x03_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J8 | Debug port | Connector_PinSocket_1.27mm:PinSocket_1x05_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J9 | Conn_01x03_Pin | Connector_PinSocket_1.27mm:PinSocket_1x03_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| J10 | Debug port | Connector_PinSocket_1.27mm:PinSocket_1x05_P1.27mm_Vertical | Component family was inferred, but package size was not. |
| RST1 | SW_DIP_x01 | Button_Switch_SMD:SW_SPST_CK_RS282G05A3 | Component family was inferred, but package size was not. |
| U1 | CH32V303RCT6 | Package_QFP:LQFP-64_10x10mm_P0.5mm | No supported OOMP component family could be inferred. |
| U2 | LM1117-3.3 | Package_TO_SOT_SMD:SOT-223 | No supported OOMP component family could be inferred. |
| U3 | 3V->VTREF | Package_SO:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U4 | VTREF->3V | Package_SO:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| U5 | VTREF<->3V | Package_SO:TSSOP-8_3x3mm_P0.65mm | No supported OOMP component family could be inferred. |
| Y1 | 8Mhz | footprints:Crystal_SMD_TXC_7M-4Pin_3.2x2.5mm_45deg | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mean00/swindle)
