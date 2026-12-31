# Base Shield/v2.0/Base Shield v2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_base_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_base_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 26 eligible references (7.7%)**. Those matches cover 1 distinct catalogue entries. The matcher excluded 10 other references. The PCB contains 34 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1, R2 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | D0 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J2 | D2 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J3 | D3 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J4 | D4 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J5 | D5 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J6 | D6 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J7 | D7 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J8 | D8 | 4P-2.0 | No supported OOMP component family could be inferred. |
| J9 | A0 | 4P-2.0-90D | No supported OOMP component family could be inferred. |
| J10 | A1 | 4P-2.0-90D | No supported OOMP component family could be inferred. |
| J11 | A2 | 4P-2.0-90D | No supported OOMP component family could be inferred. |
| J12 | A3 | 4P-2.0-90D | No supported OOMP component family could be inferred. |
| J13 | IIC | 4P-2.0 | No supported OOMP component family could be inferred. |
| J14 | IIC | 4P-2.0 | No supported OOMP component family could be inferred. |
| J15 | IIC | 4P-2.0 | No supported OOMP component family could be inferred. |
| J16 | IIC | 4P-2.0 | No supported OOMP component family could be inferred. |
| P3 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P5 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P6 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| PWR0 | GREEN | LED-2P-2.54-3MM | Component family was inferred, but package size was not. |
| RST0 | BOTTON-2P-DP | 2P-7.62X3.56-90D | Component family was inferred, but package size was not. |
| SW1 | SWITCH-2CH-6P'90D' | 6P-2CH-2.5-9.1X3.5X3.2H-90D | No supported OOMP component family could be inferred. |
| U2 | DIP Long Blue Female Header | ARDUINO-38P | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
