# kicad/sk050-triple-lfo/sk050-triple-lfo

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk050_triple_lfo_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mirdej_synkie_sk050_triple_lfo_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Back pin labels |
| :---: |
| ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **38 of 72 eligible references (52.8%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 18 other references. The PCB contains 73 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8, C11, C12 | 6 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D2, D4, D6 | 3 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R11, R13, R21, R23 | 6 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R12, R15, R22, R25 | 6 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R16, R26 | 3 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7, R17, R27 | 3 | [`electronic_resistor_0603_47000_ohm`](https://oom.lt/electronic_resistor_0603_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R18, R28 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9, R19, R29 | 3 | [`electronic_resistor_0603_75_ohm`](https://oom.lt/electronic_resistor_0603_75_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10, R20, R30 | 3 | [`electronic_resistor_0603_300_ohm`](https://oom.lt/electronic_resistor_0603_300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C3 | C-Reset | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| C4 | C-Freq | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| C9 | C-Reset | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| C10 | C-Freq | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| C13 | C-Reset | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| C14 | C-Freq | synkie_footprints:C-Universal-0603-3528 | The component value could not be normalized into an OOMP ID. |
| D1 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D5 | BAT54S | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| FB1 | FerriteBead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| FB2 | FerriteBead | synkie_footprints:L_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| J1 | reset | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J2 | cv-out | synkie_frontplate_footprints:Banana2mm-Löthülse | Component family was inferred, but package size was not. |
| J3 | Conn_01x03_Pin | synkie_footprints:Molex_KK-254_AE-6410-03A_1x03_P2.54mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J4 | reset | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J5 | cv-out | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J6 | reset | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| J7 | cv-out | synkie_frontplate_footprints:Banana2mm-Löthülse | No supported OOMP component family could be inferred. |
| N1 | Housing_Pad | synkie_frontplate_footprints:Frontplate_20mm | No supported OOMP component family could be inferred. |
| Q1 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q2 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q3 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q4 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q5 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| Q6 | MMBT2222A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| R5 | R-Freq | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R14 | R-Freq | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| R24 | R-Freq | synkie_footprints:R_0805_2012Metric_Pad1.15x1.40mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| RV1 | R_Potentiometer | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV2 | R_Potentiometer | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| RV3 | R_Potentiometer | synkie_footprints:Potentiometer_Uwe_100k_frontplate | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | TL072 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U2 | TL072 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U3 | TL072 | synkie_footprints:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mirdej/synkie)
