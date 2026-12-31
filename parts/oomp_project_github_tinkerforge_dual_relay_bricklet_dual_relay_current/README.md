# hardware/dual-relay

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_dual_relay_bricklet_dual_relay_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tinkerforge_dual_relay_bricklet_dual_relay_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **9 of 30 eligible references (30.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 21 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C3 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1, D2 | 2 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4 | 4 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D3 | 12V | kicad-libraries:MiniMelf | Component family was inferred, but package size was not. |
| D4 | LL4148 | kicad-libraries:MiniMelf | Component family was inferred, but package size was not. |
| D5 | 12V | kicad-libraries:MiniMelf | Component family was inferred, but package size was not. |
| D6 | LL4148 | kicad-libraries:MiniMelf | Component family was inferred, but package size was not. |
| FB1 | 4.7µH | kicad-libraries:NRH3015 | Component family was inferred, but package size was not. |
| FB2 | 0R | kicad-libraries:C0603E | No supported OOMP component family could be inferred. |
| J1 | AKL_5_2 | kicad-libraries:AKL_5_2 | No supported OOMP component family could be inferred. |
| J2 | AKL_5_2 | kicad-libraries:AKL_5_2 | No supported OOMP component family could be inferred. |
| J3 | AKL_5_2 | kicad-libraries:AKL_5_2 | No supported OOMP component family could be inferred. |
| P1 | CON-SENSOR | kicad-libraries:CON-SENSOR | No supported OOMP component family could be inferred. |
| Q1 | 2N7002P | kicad-libraries:SOT23GDS | Component family was inferred, but package size was not. |
| Q2 | 2N7002P | kicad-libraries:SOT23GDS | Component family was inferred, but package size was not. |
| U1 | M24C64 | kicad-libraries:SO-8 | No supported OOMP component family could be inferred. |
| U2 | ORWH-SX | kicad-libraries:ORWH-SX | No supported OOMP component family could be inferred. |
| U3 | ORWH-SX | kicad-libraries:ORWH-SX | No supported OOMP component family could be inferred. |
| U4 | CM1293A | kicad-libraries:SC-74 | No supported OOMP component family could be inferred. |
| U5 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U6 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U7 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| U8 | DRILL | kicad-libraries:DRILL_NP | Component family was inferred, but package size was not. |
| VAL | CE_5mm | CE_5mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/Tinkerforge/dual-relay-bricklet)
