# LEDBoard/Led_Board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_paradigm_hyperloop_electrical_led_board_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_paradigm_hyperloop_electrical_led_board_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 36 eligible references (30.6%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 1 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| D1 | 1 | [`electronic_led_1206`](https://oom.lt/electronic_led_1206) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3, R4, R5, R6, R7, R15, R16, R17 | 10 | [`electronic_resistor_1206_220_ohm`](https://oom.lt/electronic_resistor_1206_220_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BZ101 | Buzzer | hyperCustom:nicolaBuzzer | No supported OOMP component family could be inferred. |
| J1 | MOUNTING_HOLE | hyperCustom:MountingHole_5.5mm_Pad_Via | Component family was inferred, but package size was not. |
| J2 | MOUNTING_HOLE | hyperCustom:MountingHole_5.5mm_Pad_Via | Component family was inferred, but package size was not. |
| J3 | MOUNTING_HOLE | hyperCustom:MountingHole_5.5mm_Pad_Via | Component family was inferred, but package size was not. |
| J4 | MOUNTING_HOLE | hyperCustom:MountingHole_5.5mm_Pad_Via | Component family was inferred, but package size was not. |
| J5 | Arduino CONN 01X04 | hyperCustom:CONN_PHOENIX_1844236_4PIN | Component family was inferred, but package size was not. |
| J6 | Arduino CONN_01X04 | hyperCustom:CONN_PHOENIX_1844236_4PIN | Component family was inferred, but package size was not. |
| J7 | Arduino CONN_01X06 | hyperCustom:CONN_PHOENIX_1844252_6PIN | Component family was inferred, but package size was not. |
| J8 | VD 0 CONN_01X02 | hyperCustom:CONN_PHOENIX_1844210_2PIN | Component family was inferred, but package size was not. |
| J9 | CONN_01X02 | hyperCustom:CONN_PHOENIX_1844210_2PIN | Component family was inferred, but package size was not. |
| J10 | CONN_01X02 | hyperCustom:CONN_PHOENIX_1844210_2PIN | Component family was inferred, but package size was not. |
| J11 | LED CONN 01X16 | hyperCustom:CONN_PHOENIX_1844359_16PIN | Component family was inferred, but package size was not. |
| J12 | CONN_01X02 | hyperCustom:CONN_PHOENIX_1844210_2PIN | Component family was inferred, but package size was not. |
| J13 | LED CONN 01X04 | hyperCustom:CONN_PHOENIX_1844236_4PIN | Component family was inferred, but package size was not. |
| Q1 | MMBT2222ALT1G | foot:MMBF170LT1G | Component family was inferred, but package size was not. |
| R8 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R9 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R10 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R11 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R12 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R13 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R14 | R | Resistors_SMD:R_1206_HandSoldering | The component value could not be normalized into an OOMP ID. |
| R101 | R | Resistors_ThroughHole:R_Axial_DIN0309_L9.0mm_D3.2mm_P12.70mm_Horizontal | Component family was inferred, but package size was not. |
| R102 | R | Resistors_ThroughHole:R_Axial_DIN0309_L9.0mm_D3.2mm_P12.70mm_Horizontal | Component family was inferred, but package size was not. |
| U1 | SSR | VO14642AABTR:SOIC254P1005X390-6N | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ParadigmHyperloop/electrical)
