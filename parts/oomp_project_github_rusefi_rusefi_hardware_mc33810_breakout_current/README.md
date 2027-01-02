# MC33810-breakout/MC33810-breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_mc33810_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_rusefi_rusefi_hardware_mc33810_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **25 of 59 eligible references (42.4%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 38 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6, C7, C8, C9, C22, C25, C27, C83, C102, C103 | 11 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C4, C5, C10, C11 | 5 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_100_pico_farad`](https://oom.lt/electronic_capacitor_0603_100_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R90 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4, R137 | 3 | [`electronic_resistor_0603_100_ohm`](https://oom.lt/electronic_resistor_0603_100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | 6473423-1 | Connectors:6473423-1 | No supported OOMP component family could be inferred. |
| P1 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P2 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P3 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| P4 | Pad | hellen-one-common:PAD-TH | No supported OOMP component family could be inferred. |
| Q1 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q2 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q3 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q4 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q17 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q18 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q19 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| Q20 | ISL9V3040S3S | Package_TO_SOT_SMD:TO-263-2 | Component family was inferred, but package size was not. |
| R5 | 0.02 | kicad6-libraries:Shunt_1206 | PCB pad count or mounting type conflicts with the inferred part. |
| R6 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R7 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R8 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R9 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R10 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R11 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R12 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R13 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R138 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R139 | 0.02 | kicad6-libraries:Shunt_1206 | The exact normalized component is not present in the OOMP parts directory. |
| R140 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R141 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R142 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R143 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R144 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| R145 | 36k | Resistor_SMD:R_2512_6332Metric | The exact normalized component is not present in the OOMP parts directory. |
| R146 | 4.02k | Resistor_SMD:R_1206_3216Metric | The exact normalized component is not present in the OOMP parts directory. |
| U1 | MCZ33810EK | kicad6-libraries:Mcz33810 | No supported OOMP component family could be inferred. |
| U2 | XC6202P332MR-G | Package_TO_SOT_SMD:SOT-23 | No supported OOMP component family could be inferred. |
| U9 | MCZ33810EK | kicad6-libraries:Mcz33810 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/rusefi/rusefi-hardware)
