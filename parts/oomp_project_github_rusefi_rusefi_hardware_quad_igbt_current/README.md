# quad-igbt/quad-igbt

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_quad_igbt_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_quad_igbt_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **12 of 25 eligible references (48.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 5 other references. The PCB contains 26 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2, J3, J4 | 4 | [`mechanical_mounting_hole_3_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R5, R7 | 4 | [`electronic_resistor_0805_1000_ohm`](https://oom.lt/electronic_resistor_0805_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R4, R6, R8 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| P1 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P2 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P3 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P4 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P5 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P6 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P7 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P8 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P9 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| Q1 | ISL9V3040D3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q2 | ISL9V3040D3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q3 | ISL9V3040D3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q4 | ISL9V3040D3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/rusefi/rusefi-hardware)
