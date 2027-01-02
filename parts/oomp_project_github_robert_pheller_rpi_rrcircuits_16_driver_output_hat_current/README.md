# 16DriverOutputHAT/16DriverOutputHAT

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_16_driver_output_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_robert_pheller_rpi_rrcircuits_16_driver_output_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **0 of 20 eligible references (0.0%)**. Those matches cover 0 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| — | 0 | — | No accepted matches | — |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | .1 uf | ~ | Component family was inferred, but package size was not. |
| H1 | — | RPi_Hat:RPi_Hat_Mounting_Hole | Component family was inferred, but package size was not. |
| H2 | — | RPi_Hat:RPi_Hat_Mounting_Hole | Component family was inferred, but package size was not. |
| H3 | — | RPi_Hat:RPi_Hat_Mounting_Hole | Component family was inferred, but package size was not. |
| H4 | — | RPi_Hat:RPi_Hat_Mounting_Hole | Component family was inferred, but package size was not. |
| J0 | RPi_GPIO | RPi_Hat:Pin_Header_Straight_2x20 | Component family was inferred, but package size was not. |
| JP1 | CK A CA | ~ | No supported OOMP component family could be inferred. |
| JP2 | CK A CA | ~ | No supported OOMP component family could be inferred. |
| JP3 | CA B CK | ~ | No supported OOMP component family could be inferred. |
| JP4 | CA B CK | ~ | No supported OOMP component family could be inferred. |
| P1 | A7 A6 A5 A4 A3 A2 A1 A0 C | ScrewTerm_2.54-9 | No supported OOMP component family could be inferred. |
| P2 | C B0 B1 B2 B3 B4 B5 B6 B7 | ScrewTerm_2.54-9 | No supported OOMP component family could be inferred. |
| P3 | 0  1  2 | pin_array_3x2 | No supported OOMP component family could be inferred. |
| RP1 | 1.5K Ohms | ~ | PCB pad count or mounting type conflicts with the inferred part. |
| RP2 | 1.5K Ohms | ~ | PCB pad count or mounting type conflicts with the inferred part. |
| RR1 | 10K Ohms | ~ | PCB pad count or mounting type conflicts with the inferred part. |
| T1 | + 12V - | ScrewTerm2.54-2 | No supported OOMP component family could be inferred. |
| U1 | MCP23017 | ~ | No supported OOMP component family could be inferred. |
| U2 | TBD62X83A | DIP-18__300 | No supported OOMP component family could be inferred. |
| U3 | TBD62X83A | DIP-18__300 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/RobertPHeller/RPi-RRCircuits)
