# LCCCANCape/LCCCANCape

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_lcccancape_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_lcccancape_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 27 eligible references (22.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 24 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C4 | 2 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_47_nano_farad`](https://oom.lt/electronic_capacitor_0603_47_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5 | 2 | [`electronic_resistor_0603_5600_ohm`](https://oom.lt/electronic_resistor_0603_5600_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 15 uf 35V | Capacitors_SMD:CP_Elec_4x5.7 | Component family was inferred, but package size was not. |
| D2 | DFLS240-7 | Diodes_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| D3 | DFLS240-7 | Diodes_SMD:D_PowerDI-123 | Component family was inferred, but package size was not. |
| J1 | RJ45 | RJ45-8N-S:RJ45_8N-S | No supported OOMP component family could be inferred. |
| J2 | RJ45 | RJ45-8N-S:RJ45_8N-S | No supported OOMP component family could be inferred. |
| J3 | Console Feed Through | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| JMP1 | Termination | Pin_Headers:Pin_Header_Straight_2x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| JP1 | A0 | Jumpers_SMD:JP_0603_Open | No supported OOMP component family could be inferred. |
| JP2 | A1 | Jumpers_SMD:JP_0603_Open | No supported OOMP component family could be inferred. |
| JP3 | WP | Jumpers_SMD:JP_0603_Closed | No supported OOMP component family could be inferred. |
| P8 | BeagleBone_Black_Header | Socket_BeagleBone_Black:Socket_BeagleBone_Black | No supported OOMP component family could be inferred. |
| P9 | BeagleBone_Black_Header | Socket_BeagleBone_Black:Socket_BeagleBone_Black | No supported OOMP component family could be inferred. |
| R2 | 60 Ohms | Resistors_SMD:R_1206 | The exact normalized component is not present in the OOMP parts directory. |
| R3 | 60 Ohms | Resistors_SMD:R_1206 | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 4.75K Ohms | Resistors_SMD:R_0603 | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 4.75K Ohms | Resistors_SMD:R_0603 | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 4.75K Ohms | Resistors_SMD:R_0603 | The exact normalized component is not present in the OOMP parts directory. |
| T1 | + 15 in - | Connectors_Terminal_Blocks:TerminalBlock_Pheonix_MPT-2.54mm_2pol | No supported OOMP component family could be inferred. |
| T2 | + 15 out - | Connectors_Terminal_Blocks:TerminalBlock_Pheonix_MPT-2.54mm_2pol | No supported OOMP component family could be inferred. |
| U2 | CAT24C256W | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |
| U3 | TCAN332DR | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RobertPHeller/RPi-RRCircuits)
