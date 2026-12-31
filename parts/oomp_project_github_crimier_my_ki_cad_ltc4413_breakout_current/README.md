# Power stuff/ltc4413_breakout/ltc4413_breakout

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_ltc4413_breakout_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_ltc4413_breakout_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **4 of 16 eligible references (25.0%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 7 other references. The PCB contains 16 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4 | 2 | [`electronic_capacitor_0805_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0805_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| Q1 | IRLML6401 | TO_SOT_Packages_SMD:SOT-23_Handsoldering | Component family was inferred, but package size was not. |
| U1 | LTC4413 | Housings_DFN_QFN:DFN-10-1EP_3x3mm_Pitch0.5mm | No supported OOMP component family could be inferred. |
| W1 | CH_IN | Measurement_Points:Measurement_Point_Round-SMD-Pad_Big | No supported OOMP component family could be inferred. |
| W2 | ENBA | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W3 | ENBB | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W4 | VBAT | Measurement_Points:Measurement_Point_Round-SMD-Pad_Big | No supported OOMP component family could be inferred. |
| W5 | OVP | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W6 | GND | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W7 | OVI | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |
| W8 | OUTA | Measurement_Points:Measurement_Point_Round-SMD-Pad_Big | No supported OOMP component family could be inferred. |
| W9 | OUTB | Measurement_Points:Measurement_Point_Round-SMD-Pad_Big | No supported OOMP component family could be inferred. |
| W10 | STAT | Measurement_Points:Measurement_Point_Round-SMD-Pad_Small | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CRImier/MyKiCad)
