# Hw/ArduinoShieldLoRa

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_cat_wanshield_arduino_shield_lo_ra_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_electronic_cats_cat_wanshield_arduino_shield_lo_ra_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **7 of 25 eligible references (28.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 27 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A1 | ANT | ArduinoShieldLoRa:SMA_EDGELAUNCH_UFL | No supported OOMP component family could be inferred. |
| J1 | DIO1 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | DIO4 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J3 | CONN_01X01 | Wire_Pads:SolderWirePad_single_0-8mmDrill | Component family was inferred, but package size was not. |
| J4 | DIO3 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J5 | DIO5 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J6 | DIO2 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| P1 | Power | Socket_Arduino_Uno:Socket_Strip_Arduino_1x08 | No supported OOMP component family could be inferred. |
| P2 | Analog | Socket_Arduino_Uno:Socket_Strip_Arduino_1x06 | No supported OOMP component family could be inferred. |
| P3 | Digital | Socket_Arduino_Uno:Socket_Strip_Arduino_1x10 | No supported OOMP component family could be inferred. |
| P4 | Digital | Socket_Arduino_Uno:Socket_Strip_Arduino_1x08 | No supported OOMP component family could be inferred. |
| P5 | CONN_01X01 | Socket_Arduino_Uno:Arduino_1pin | No supported OOMP component family could be inferred. |
| P6 | CONN_01X01 | Socket_Arduino_Uno:Arduino_1pin | No supported OOMP component family could be inferred. |
| P7 | CONN_01X01 | Socket_Arduino_Uno:Arduino_1pin | No supported OOMP component family could be inferred. |
| P8 | CONN_01X01 | Socket_Arduino_Uno:Arduino_1pin | No supported OOMP component family could be inferred. |
| svg2mod | electronic | Aesthetics:titule_electronic_med | No supported OOMP component family could be inferred. |
| U1 | RFM95 | agroin:RFM95W | No supported OOMP component family could be inferred. |
| U2 | 74HC4050D | SO16 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ElectronicCats/CatWANShield)
