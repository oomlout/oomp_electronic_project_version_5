# Techbox Tricks/v1.0/Grove - Tricks v1.0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_tricks_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_tricks_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 73 eligible references (34.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 22 other references. The PCB contains 95 footprints. Assembly placement coverage is unavailable. The match total includes 12 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_27_pico_farad`](https://oom.lt/electronic_capacitor_0603_27_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D3 | 2 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7, R10 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R8, R9 | 3 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_1206_100_ohm`](https://oom.lt/electronic_resistor_1206_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| TWIG1, TWIG2, TWIG3, TWIG4, TWIG5, TWIG6, TWIG7, TWIG8, TWIG9, TWIG10, U2, U5 | 12 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt`](https://oom.lt/electronic_ic_amplifier_dual_operational_amplifier_soic_8_stmicroelectronics_lmv358idt) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BUZ1 | YMD-12065 | 2P-7.6-D12X6.5H | No supported OOMP component family could be inferred. |
| D2 | LED-3MM | LED-2P-2.54-3MM | Component family was inferred, but package size was not. |
| GND0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| J1 | TWIG_2.0-DIP-FEMALE | 2.0_1X4 | No supported OOMP component family could be inferred. |
| J2 | DIP Grove | 4P-2.0 | No supported OOMP component family could be inferred. |
| J3 | GROVE-CONNECTOR-DIP-2.0 | HW4-2.0 | No supported OOMP component family could be inferred. |
| J4 | TILT | TILT | No supported OOMP component family could be inferred. |
| J5 | GROVE-CONNECTOR-DIP-2.0 | HW4-2.0 | No supported OOMP component family could be inferred. |
| J6 | GROVE-4P-2.0-3470130P1 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J7 | TWIG_2.0 | HW4-2.0 | No supported OOMP component family could be inferred. |
| LIGHT0 | HEADER_1X2_2.54 | CK_1_2 | No supported OOMP component family could be inferred. |
| NC0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| NC1 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| NC2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| NC3 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| NC4 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| NC6 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| P1 | PAD'D450MIL' | 1P-D450 | No supported OOMP component family could be inferred. |
| P2 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P5 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P6 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P7 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P8 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P9 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| PSR0 | PSR | PSR | No supported OOMP component family could be inferred. |
| Q1 | S9013 | SOT23 | Component family was inferred, but package size was not. |
| R6 | 10K | RTRIM3214W | PCB pad count or mounting type conflicts with the inferred part. |
| SIG0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP1 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP2 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP3 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP5 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP6 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP8 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP9 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP11 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP12 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP13 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP15 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP16 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP17 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP18 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| TP19 | TEST-POINT'4545' | TP-D45MIL | No supported OOMP component family could be inferred. |
| U1 | 002-LMV358 | SO08 | No supported OOMP component family could be inferred. |
| U3 | TTP223 | SOT23-6L | No supported OOMP component family could be inferred. |
| VCC0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
