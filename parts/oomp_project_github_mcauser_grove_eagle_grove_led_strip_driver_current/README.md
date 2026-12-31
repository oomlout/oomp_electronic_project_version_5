# LED Strip Driver/v1.2/Grove - LED Strip driver V1.2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_led_strip_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_led_strip_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 32 eligible references (37.5%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 8 other references. The PCB contains 39 footprints. Assembly placement coverage is unavailable. The match total includes 10 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2, U3, U4, U6, U7, U8, U9, U10, U11, U12 | 10 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C4 | 16v_10uF | AVX-A | Component family was inferred, but package size was not. |
| C5 | 10v_22uF | AVX-A | Component family was inferred, but package size was not. |
| D1 | ss0520 | SOD123 | The component value could not be normalized into an OOMP ID. |
| IN0 | TWIG-4P-2.0-SMD-FEMALE-REINFORCE'DD' | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| J1 | SCREW-TERMINAL-2P'3.5' | 2P-3.5 | No supported OOMP component family could be inferred. |
| J3 | 4 Terminal | 4P-3.5 | No supported OOMP component family could be inferred. |
| OUT0 | TWIG-4P-2.0-SMD-FEMALE-REINFORCE'DD' | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| P1 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P2 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| Q1 | P3055LDG | TO252 | Component family was inferred, but package size was not. |
| Q2 | P3055LDG | TO252 | Component family was inferred, but package size was not. |
| Q3 | P3055LDG | TO252 | Component family was inferred, but package size was not. |
| Q4 | 2N7002 / 044008001 | SOT23 | Component family was inferred, but package size was not. |
| Q5 | 2N7002 / 044008001 | SOT23 | Component family was inferred, but package size was not. |
| R2 | 3.3k | R1206-8 | PCB pad count or mounting type conflicts with the inferred part. |
| R3 | R-4R-1206 | 1206-8-3.3X2.4 | PCB pad count or mounting type conflicts with the inferred part. |
| U1 | P9813 | SSOP16 | No supported OOMP component family could be inferred. |
| U5 | 78M05 | TO252 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
