# BLE/v1.0/Grove - BLE v1.0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_ble_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_ble_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **22 of 43 eligible references (51.2%)**. Those matches cover 9 distinct catalogue entries. The matcher excluded 94 other references. The PCB contains 129 footprints. Assembly placement coverage is unavailable. The match total includes 10 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_22_pico_farad`](https://oom.lt/electronic_capacitor_0603_22_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_680000_ohm`](https://oom.lt/electronic_resistor_0603_680000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0603_150000_ohm`](https://oom.lt/electronic_resistor_0603_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3, U4, U5, U6, U7, U8, U9, U11, U12, U$6 | 10 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C6 | 47uF/10v | AVX-B | Component family was inferred, but package size was not. |
| D2 | 6.2v-250mW | SOD123-2.7X1.6 | Component family was inferred, but package size was not. |
| GND0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| J2 | TWIG-4P-2.0-SMD-FEMALE-REINFORCE'DD' | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| L1 | 10uH | 1813 | Component family was inferred, but package size was not. |
| L2 | 470R 2A | L0805 | No supported OOMP component family could be inferred. |
| P1 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P2 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| Q1 | 2n7002 | SOT23 | Component family was inferred, but package size was not. |
| Q2 | 2n7002 | SOT23 | Component family was inferred, but package size was not. |
| RX0 | PAD-TEST-POINT'4545' | TP_4545 | Component family was inferred, but package size was not. |
| TP1 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TX0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| U1 | TD6810 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | HM-11 | 16P-18.5X13.5X0.8 | No supported OOMP component family could be inferred. |
| UNK3V3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| VCC0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
