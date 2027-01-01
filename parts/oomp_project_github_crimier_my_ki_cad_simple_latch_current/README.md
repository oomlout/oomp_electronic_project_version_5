# Logic stuff/simple_latch/simple_latch

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_simple_latch_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_crimier_my_ki_cad_simple_latch_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 13 eligible references (15.4%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 13 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R3 | 2 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_Small | Capacitors_SMD:C_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C2 | C_Small | Capacitors_SMD:C_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| C3 | C_Small | Capacitors_SMD:C_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| J1 | BUTTON | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J2 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| J3 | CONN_01X02 | Pin_Headers:Pin_Header_Straight_1x02_Pitch2.54mm | Component family was inferred, but package size was not. |
| Q1 | BC547 | simple_latch:SOT-23_BC847B_Handsoldering | Component family was inferred, but package size was not. |
| R2 | 5M | Resistors_SMD:R_0603_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| R4 | R_Small | Resistors_SMD:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R5 | R_Small | Resistors_SMD:R_0603_HandSoldering | The component value could not be normalized into an OOMP ID. |
| U1 | 4011 | Housings_SOIC:SOIC-14_3.9x8.7mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/CRImier/MyKiCad)
