# hardware/link-adapter/link-adapter

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_link_adapter_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_jkominek_piano_conversion_link_adapter_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 42 eligible references (42.9%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 29 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8 | 4 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0805_10_nano_farad`](https://oom.lt/electronic_capacitor_0805_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0805_47_pico_farad`](https://oom.lt/electronic_capacitor_0805_47_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4 | 4 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_27_ohm`](https://oom.lt/electronic_resistor_0805_27_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0805_3000_ohm`](https://oom.lt/electronic_resistor_0805_3000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R14 | 1 | [`electronic_resistor_0805_120_ohm`](https://oom.lt/electronic_resistor_0805_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| FB1 | MPZ2012S601AT000‎ | Inductors_SMD:L_0805_HandSoldering | The component value could not be normalized into an OOMP ID. |
| J1 | ToADC | Connectors:RJ45_8 | No supported OOMP component family could be inferred. |
| J2 | ToMaster | Connectors:RJ45_8 | No supported OOMP component family could be inferred. |
| J3 | USB_B | Connectors:USB_B | No supported OOMP component family could be inferred. |
| J4 | FTDI Header | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | Component family was inferred, but package size was not. |
| J5 | PowerJumper | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J6 | CBUS | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J7 | FORLED | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J8 | AltUSB | Pin_Headers:Pin_Header_Straight_1x04_Pitch2.54mm | Component family was inferred, but package size was not. |
| J9 | CurrentProbe | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| Q1 | NX7002BKW | TO_SOT_Packages_SMD:SOT-323_SC-70_Handsoldering | Component family was inferred, but package size was not. |
| R3 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R4 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R6 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 620 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 6000 | Resistors_SMD:R_0805_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| TP1 | MPWRGOOD | Pin_Headers:Pin_Header_Straight_1x01_Pitch2.54mm | No supported OOMP component family could be inferred. |
| U1 | ISL83490 | SMD_Packages:SOIC-8-N | No supported OOMP component family could be inferred. |
| U2 | FT230XS | Housings_SSOP:SSOP-16_3.9x4.9mm_Pitch0.635mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/jkominek/piano-conversion)
