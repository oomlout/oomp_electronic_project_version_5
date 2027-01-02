# attinyx5_programming/attinyx5_programming

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zero_phone_zero_phone_mod_pcbs_attinyx5_programming_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_zero_phone_zero_phone_mod_pcbs_attinyx5_programming_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **1 of 11 eligible references (9.1%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 15 other references. The PCB contains 11 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | C_Small | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| C2 | C_Small | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| C3 | C_Small | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| C4 | C_Small | Capacitors_SMD:C_0805 | The component value could not be normalized into an OOMP ID. |
| CON1 | AVR-ISP-6 | Pin_Headers:Pin_Header_Straight_2x03_Pitch1.27mm_SMD | No supported OOMP component family could be inferred. |
| JP1 | Jumper | footprints:GS2_SMALL | No supported OOMP component family could be inferred. |
| P2 | CONN_01X06 | Pin_Headers:Pin_Header_Straight_1x06_Pitch2.54mm | No supported OOMP component family could be inferred. |
| U1 | ATTINY85-20SU | Housings_SOIC:SSO-8_6.8x5.9mm_Pitch1.27mm_Clearance7mm | No supported OOMP component family could be inferred. |
| U2 | ATTINY13-20SU | Housings_SOIC:SSO-8_6.8x5.9mm_Pitch1.27mm_Clearance7mm | No supported OOMP component family could be inferred. |
| Y1 | Crystal | Crystals:Crystal_HC49-U_Vertical | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ZeroPhone/ZeroPhone-Mod-PCBs)
