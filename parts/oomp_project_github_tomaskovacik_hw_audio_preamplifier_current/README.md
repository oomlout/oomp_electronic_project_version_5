# kicad/audio_preamplifier/audio_preamplifier

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_audio_preamplifier_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_tomaskovacik_hw_audio_preamplifier_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 22 eligible references (50.0%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 13 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C11 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9, R10, R11 | 4 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12, R13, R14, R15 | 4 | [`electronic_resistor_0805_100000_ohm`](https://oom.lt/electronic_resistor_0805_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16, R17 | 2 | [`electronic_resistor_0805_2200000_ohm`](https://oom.lt/electronic_resistor_0805_2200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 47m/25V | Capacitors_Tantalum_SMD:CP_Tantalum_Case-D_EIA-7343-31_Hand | Component family was inferred, but package size was not. |
| C4 | 47m/25V | Capacitors_Tantalum_SMD:CP_Tantalum_Case-D_EIA-7343-31_Hand | Component family was inferred, but package size was not. |
| C5 | 2m2/16V | Capacitors_Tantalum_SMD:TantalC_SizeA_EIA-3216_HandSoldering | The exact normalized component is not present in the OOMP parts directory. |
| C6 | 10m/16V | Capacitors_SMD:CP_Elec_5x5.8 | Component family was inferred, but package size was not. |
| C7 | 10m/16V | Capacitors_SMD:CP_Elec_5x5.8 | Component family was inferred, but package size was not. |
| C8 | 10m/16V | Capacitors_SMD:CP_Elec_5x5.8 | Component family was inferred, but package size was not. |
| C9 | 10m/16V | Capacitors_SMD:CP_Elec_5x5.8 | Component family was inferred, but package size was not. |
| L1 | 330uH | Inductors.pretty:Inductor_1212 | Component family was inferred, but package size was not. |
| P2 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x03_Pitch2.54mm | No supported OOMP component family could be inferred. |
| P3 | CONN_01X03 | Pin_Headers:Pin_Header_Straight_1x05_Pitch2.54mm | No supported OOMP component family could be inferred. |
| U3 | TL072 | Housings_SOIC:SOIC-8_3.9x4.9mm_Pitch1.27mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/tomaskovacik/hw)
