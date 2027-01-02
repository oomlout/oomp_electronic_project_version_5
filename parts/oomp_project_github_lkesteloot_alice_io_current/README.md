# alice3/kicad/IO/IO

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lkesteloot_alice_io_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_lkesteloot_alice_io_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

## Component matching

OOMP matched **0 of 22 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 38 other references. The PCB contains 22 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 22µF | Capacitors_ThroughHole:C_Radial_D5_L11_P2 | Component family was inferred, but package size was not. |
| C2 | 470µF | Capacitors_ThroughHole:C_Radial_D13_L25_P5 | Component family was inferred, but package size was not. |
| CON1 | SD_Card | Connect:SD_Card_Receptacle | No supported OOMP component family could be inferred. |
| HEART1 | LED | LEDs:LED-5MM | Component family was inferred, but package size was not. |
| INFO1 | LED | LEDs:LED-5MM | Component family was inferred, but package size was not. |
| PANIC1 | LED | LEDs:LED-5MM | Component family was inferred, but package size was not. |
| R0 | 68K | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R1 | 68K | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R2 | 68K | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R3 | 68K | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R4 | 220 | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R5 | 220 | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| R6 | 220 | Resistors_ThroughHole:Resistor_Horizontal_RM10mm | Component family was inferred, but package size was not. |
| U1 | MiniM4-D40 | Housings_DIP:DIP-40_W15.24mm | No supported OOMP component family could be inferred. |
| U2 | LEVELCONVERTER | level converter:LEVELCONV | No supported OOMP component family could be inferred. |
| U3 | LEVELCONVERTER | level converter:LEVELCONV | No supported OOMP component family could be inferred. |
| U4 | LEVELCONVERTER | level converter:LEVELCONV | No supported OOMP component family could be inferred. |
| U5 | LEVELCONVERTER | level converter:LEVELCONV | No supported OOMP component family could be inferred. |
| U6 | Alice_3_bus | Pin_Headers:Pin_Header_Straight_2x10 | No supported OOMP component family could be inferred. |
| U7 | DFROBOT_FTDI_BASIC | ftdi basic breakout:FTDIBASIC | No supported OOMP component family could be inferred. |
| U8 | LM2937-3.3 | Power_Integrations:TO-220 | No supported OOMP component family could be inferred. |
| X1 | MINI_DIN_6 | r_mini_din:Mini_din6 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/lkesteloot/alice)
