# kicad/extruder

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mtu_most_filament_extruder_extruder_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mtu_most_filament_extruder_extruder_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 37 eligible references (2.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| cpu1 | 1 | [`electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au`](https://oom.lt/electronic_ic_microcontroller_8_bit_avr_tqfp_32_7_mm_x_7_mm_microchip_atmega328p_au) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C22pF | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| C2 | C22pF | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| ctemp1 | CP10uF | Capacitors_SMD:c_elec_3x5.3 | Component family was inferred, but package size was not. |
| D1 | D | Diodes_SMD:DO-214AC | Component family was inferred, but package size was not. |
| D2 | D | Diodes_SMD:DO-214AC | Component family was inferred, but package size was not. |
| D3 | D | Diodes_SMD:DO-214AC | Component family was inferred, but package size was not. |
| P1 | therm | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P2 | lcd | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P3 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| P4 | qc | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P5 | ftdi | Pin_Headers:Pin_Header_Straight_1x06 | No supported OOMP component family could be inferred. |
| P6 | servo | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P7 | hall | Pin_Headers:Pin_Header_Straight_1x03 | No supported OOMP component family could be inferred. |
| P8 | htr | screw_terminals:2Screw | No supported OOMP component family could be inferred. |
| P9 | winder | Pin_Headers:Pin_Header_Straight_1x02 | No supported OOMP component family could be inferred. |
| P10 | auger | screw_terminals:2Screw | No supported OOMP component family could be inferred. |
| P11 | enc | Pin_Headers:Pin_Header_Straight_1x04 | No supported OOMP component family could be inferred. |
| P12 | icsp | Pin_Headers:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| P13 | pwr | screw_terminals:2Screw | No supported OOMP component family could be inferred. |
| P14 | 24V | Pin_Headers:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| P15 | 5V | Pin_Headers:Pin_Header_Straight_2x03 | No supported OOMP component family could be inferred. |
| P16 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| P17 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| P18 | CONN_01X01 | Connect:1pin | No supported OOMP component family could be inferred. |
| PSU1 | DC-DC_Buck | DC-DC_Buck:7-28V | No supported OOMP component family could be inferred. |
| Q1 | IRLR2905PBF | TO_SOT_Packages_SMD:TO-252-2Lead | Component family was inferred, but package size was not. |
| Q2 | IRLR2905PBF | TO_SOT_Packages_SMD:TO-252-2Lead | Component family was inferred, but package size was not. |
| Q3 | IRLR2905PBF | TO_SOT_Packages_SMD:TO-252-2Lead | Component family was inferred, but package size was not. |
| R1 | R100k | Resistors_SMD:R_0603 | The component value could not be normalized into an OOMP ID. |
| R2 | R100k | Resistors_SMD:R_0603 | The component value could not be normalized into an OOMP ID. |
| R3 | R100k | Resistors_SMD:R_0603 | The component value could not be normalized into an OOMP ID. |
| rtemp1 | R4.7k | Resistors_SMD:R_1206 | The component value could not be normalized into an OOMP ID. |
| W1 | TEST_1P | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| W3 | TEST_1P | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| W4 | TEST_1P | Pin_Headers:Pin_Header_Straight_1x01 | No supported OOMP component family could be inferred. |
| Y1 | Crystal | Crystals:Crystal_HC49-SD_SMD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mtu-most/filament_extruder)
