# rs485-moist-sensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_miceuz_rs485_moist_sensor_rs485_moist_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_miceuz_rs485_moist_sensor_rs485_moist_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **16 of 29 eligible references (55.2%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 23 other references. The PCB contains 31 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C6, C7, C8, C9 | 5 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5 | 2 | [`electronic_capacitor_0603_1_nano_farad`](https://oom.lt/electronic_capacitor_0603_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R9 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0603_330_ohm`](https://oom.lt/electronic_resistor_0603_330_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7, R8 | 4 | [`electronic_resistor_0603_1000000_ohm`](https://oom.lt/electronic_resistor_0603_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 13p | Capacitors_SMD:C_0603 | The exact normalized component is not present in the OOMP parts directory. |
| C2 | 13p | Capacitors_SMD:C_0603 | The exact normalized component is not present in the OOMP parts directory. |
| D1 | MMDL770T1G | SMD_Packages:SOD-523 | Component family was inferred, but package size was not. |
| D2 | MMDL770T1G | SMD_Packages:SOD-523 | Component family was inferred, but package size was not. |
| D4 | NUP4004M5T1G | Housings_SOT-23_SOT-143_TSOT-6:SOT-23-5 | Component family was inferred, but package size was not. |
| IC1 | ATTINY441-SSU | Housings_SOIC:SOIC-14_3.9x8.7mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| P1 | CONN_02X03 | Pin_Headers:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| P2 | CONN_01X04 | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | Q_PMOS_GSD | Housings_SOT-23_SOT-143_TSOT-6:SOT-23 | Component family was inferred, but package size was not. |
| TH1 | NCP18XH103F03RB | Resistors_SMD:R_0603 | No supported OOMP component family could be inferred. |
| U1 | SN65HVD72 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U2 | MCP1702 | Housings_SOT-23_SOT-143_TSOT-6:SOT-23 | No supported OOMP component family could be inferred. |
| X1 | 16MHz | Crystals:Crystal_HC49-SD_SMD | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Miceuz/rs485-moist-sensor)
