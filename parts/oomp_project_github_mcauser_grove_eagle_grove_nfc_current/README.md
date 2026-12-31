# NFC/v1.0/Grove - NFC v1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_nfc_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_nfc_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **36 of 63 eligible references (57.1%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 100 other references. The PCB contains 149 footprints. Assembly placement coverage is unavailable. The match total includes 10 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3, C4, C11, C17, C18 | 6 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C5, C10, C15 | 4 | [`electronic_capacitor_0402_22_pico_farad`](https://oom.lt/electronic_capacitor_0402_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C6, C8 | 2 | [`electronic_capacitor_0402_56_pico_farad`](https://oom.lt/electronic_capacitor_0402_56_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C7, C9 | 2 | [`electronic_capacitor_0402_220_pico_farad`](https://oom.lt/electronic_capacitor_0402_220_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C13 | 1 | [`electronic_capacitor_0402_1_nano_farad`](https://oom.lt/electronic_capacitor_0402_1_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C14 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R12, R13, R14 | 4 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4 | 2 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R9, R11 | 3 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_1600_ohm`](https://oom.lt/electronic_resistor_0402_1600_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$5, U$6, U$7, U$8, U$9, U$10, U$11, U$12, U$13 | 10 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ANT1 | UFL | 4P-U-FL | No supported OOMP component family could be inferred. |
| C12 | 16V 10uF | AVX-A | Component family was inferred, but package size was not. |
| C16 | 16V 10uF | AVX-A | Component family was inferred, but package size was not. |
| J1 | HEADER-5P-2.54 | 5P-2.54 | Component family was inferred, but package size was not. |
| J3 | TWIG-4P-2.0-SMD-FEMALE-REINFORCE'90D' | 4P-SMD-2.0-90D | No supported OOMP component family could be inferred. |
| L1 | 560nH | L0603 | The exact normalized component is not present in the OOMP parts directory. |
| L2 | 560nH | L0603 | The exact normalized component is not present in the OOMP parts directory. |
| P1 | PAD-JUMPER-3P-4040 | 3P-SMD-4.1X1.5 | No supported OOMP component family could be inferred. |
| P2 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P5 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| Q1 | MOSFET-N'SOT23' | SOT23 | Component family was inferred, but package size was not. |
| Q2 | MOSFET-N'SOT23' | SOT23 | Component family was inferred, but package size was not. |
| R3 | 1.5R | R0402 | The exact normalized component is not present in the OOMP parts directory. |
| R5 | 1.5R | R0402 | The exact normalized component is not present in the OOMP parts directory. |
| TP1 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP4 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP5 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP6 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP7 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP8 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| U1 | XC6206MR | SOT23 | No supported OOMP component family could be inferred. |
| U2 | PN5321A3HN | HVQFN40 | No supported OOMP component family could be inferred. |
| Y1 | 27.12MHz | 4P-SMD-3.2X2.5 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
