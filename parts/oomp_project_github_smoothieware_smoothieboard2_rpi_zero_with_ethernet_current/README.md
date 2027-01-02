# extension-boards/raspberry-pi-zero-ethernet/RPi zero with ethernet

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_smoothieware_smoothieboard2_rpi_zero_with_ethernet_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_smoothieware_smoothieboard2_rpi_zero_with_ethernet_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **26 of 42 eligible references (61.9%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 44 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C10 | 2 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0603_18_pico_farad`](https://oom.lt/electronic_capacitor_0603_18_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C7, C8, C9, C11, C12, C13 | 7 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3, D4 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| M1, M2, M3, M4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R8, R9 | 4 | [`electronic_resistor_0603_220_ohm`](https://oom.lt/electronic_resistor_0603_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0603_49_9_ohm`](https://oom.lt/electronic_resistor_0603_49_9_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 3.3uF/100V | Capacitors_SMD:C_1206 | The exact normalized component is not present in the OOMP parts directory. |
| CON1 | HR911105A | Smoothie-Connectors:HR911105A | No supported OOMP component family could be inferred. |
| D1 | MBRA210LT3G | Diodes_SMD:SMA_Standard | Component family was inferred, but package size was not. |
| D2 | MBRA210LT3G | Diodes_SMD:SMA_Standard | Component family was inferred, but package size was not. |
| L1 | MPZ1608S300A | Resistors_SMD:R_0603 | No supported OOMP component family could be inferred. |
| P1 | CONN_01X02 | Smoothie-Connectors:FCI_20020110-C021A01LF | No supported OOMP component family could be inferred. |
| P2 | CONN_01X20 | Pin_Headers:Pin_Header_Straight_1x20_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | CONN_02X20 | Pin_Headers:Pin_Header_Straight_2x20_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P4 | CONN_02X05 | Smoothie-Connectors:SHF-105-01-L-D-SM-LC | No supported OOMP component family could be inferred. |
| P5 | CONN_01X20 | Pin_Headers:Pin_Header_Straight_1x20_Pitch2.54mm | No supported OOMP component family could be inferred. |
| Q1 | BSS214N | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | BSS214N | TO_SOT_Packages_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R1 | 2k32 1% | Resistors_SMD:R_0603 | The exact normalized component is not present in the OOMP parts directory. |
| U1 | R-78HB5.0-0.5L | Smoothie-Regulators:R-78HBx.x-x.xL | No supported OOMP component family could be inferred. |
| U2 | ENC28J60-I/ML | Housings_DFN_QFN:QFN-28-1EP_6x6mm_Pitch0.65mm | No supported OOMP component family could be inferred. |
| Y1 | 25MHz | Crystals:Crystal_SMD_HC49-SD | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Smoothieware/Smoothieboard2)
