# Gas Sensor(MQ2)/v1.4/Grove-Gas Sensor v1.4

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_gas_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_gas_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 30 eligible references (40.0%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 70 other references. The PCB contains 98 footprints. Assembly placement coverage is unavailable. The match total includes 10 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C2, C4 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$2, U$6, U$7, U$8, U$9, U$10, U$11, U$12, U$13, U$14 | 10 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C5 | 100uF/6.3v | AVX-B | Component family was inferred, but package size was not. |
| J1 | Gas Sensor Socket | 6P-D17.6X9.8H | No supported OOMP component family could be inferred. |
| J2 | TWIG-2.0-LEADED | 4P-LEADED-2.0 | No supported OOMP component family could be inferred. |
| L2 | CD32-100 | SD32-4R7MC | No supported OOMP component family could be inferred. |
| P1 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P2 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| R1 | 10K | PACKAGE__RESISTANCE | PCB pad count or mounting type conflicts with the inferred part. |
| TP1 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP4 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP5 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP6 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP7 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| TP8 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| U1 | ETA1036 | SOT23-5 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
