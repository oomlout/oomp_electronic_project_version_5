# Hw/CatWAN-Relay

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_cat_wan_relay_cat_wan_relay_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_cat_wan_relay_cat_wan_relay_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **20 of 48 eligible references (41.7%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 50 other references. The PCB contains 49 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4, C5 | 3 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D6, D7 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4, R7 | 3 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R5, R10 | 3 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R6, R8 | 3 | [`electronic_resistor_0805_330_ohm`](https://oom.lt/electronic_resistor_0805_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R11 | 2 | [`electronic_resistor_0805_120_ohm`](https://oom.lt/electronic_resistor_0805_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AE1 | Antenna_Shield | Connectors:MOLEX_1661 | No supported OOMP component family could be inferred. |
| C2 | 470uF | Capacitor_SMD:C_Elec_6.3x7.7 | Component family was inferred, but package size was not. |
| D1 | FM4007W-W | agroin:F4007 | Component family was inferred, but package size was not. |
| D2 | FM4007W-W | agroin:F4007 | Component family was inferred, but package size was not. |
| D3 | FM4007W-W | agroin:F4007 | Component family was inferred, but package size was not. |
| D4 | FM4007W-W | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D5 | MBR120 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D8 | MBR120 | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| J2 | INPUTS | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-9-5.08_1x09_P5.08mm_Horizontal | Component family was inferred, but package size was not. |
| J3 | OUTPUTS | TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-9-5.08_1x09_P5.08mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | SWD | Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical | PCB pad count or mounting type conflicts with the inferred part. |
| J10 | USB_B | USB:629105150521 | No supported OOMP component family could be inferred. |
| JP1 | ADJ | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| svg2mod | electronic | Aesthetics:titule_electronic_med | No supported OOMP component family could be inferred. |
| SW1 | RST | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| U1 | ATSAMD21E | Package_QFP:TQFP-32_7x7mm_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | RFM95W-915-868 | agroin:RFM95W | No supported OOMP component family could be inferred. |
| U3 | LTV-817 | Package_DIP:DIP-4_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| U4 | LTV-817 | Package_DIP:DIP-4_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| U5 | LTV-817 | Package_DIP:DIP-4_W7.62mm_Socket | No supported OOMP component family could be inferred. |
| U6 | LM2596_DC-DC | agroin:LM2596DC-DC | No supported OOMP component family could be inferred. |
| U7 | AP2114H-3.3TRG1 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| Y1 | UD2-3NU | agroin:UD2-3NU | No supported OOMP component family could be inferred. |
| Y2 | UD2-3NU | agroin:UD2-3NU | No supported OOMP component family could be inferred. |
| Y3 | UD2-3NU | agroin:UD2-3NU | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/CatWAN_Relay)
