# Base Shield for NodeMCU/v1.0/Grove Base Shield for NodeMCU v1.0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_base_shield_for_node_mcu_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_base_shield_for_node_mcu_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 23 eligible references (8.7%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 54 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| PWR0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| A0 | DIP GROVE | HW4-2.0 | No supported OOMP component family could be inferred. |
| D3 | DIP GROVE | HW4-2.0 | Component family was inferred, but package size was not. |
| D5 | DIP GROVE | HW4-2.0 | Component family was inferred, but package size was not. |
| D6 | DIP GROVE | HW4-2.0 | Component family was inferred, but package size was not. |
| D7 | DIP GROVE | HW4-2.0 | Component family was inferred, but package size was not. |
| D8 | DIP GROVE | HW4-2.0 | Component family was inferred, but package size was not. |
| I2C0 | DIP GROVE | HW4-2.0 | No supported OOMP component family could be inferred. |
| I2C_0 | DIP GROVE | HW4-2.0 | No supported OOMP component family could be inferred. |
| J1 | HEADER-15P'2.54' | H15-2.54 | Component family was inferred, but package size was not. |
| J2 | HEADER-15P'2.54' | H15-2.54 | Component family was inferred, but package size was not. |
| J13 | HEADER-15P'2.54' | H15-2.54 | Component family was inferred, but package size was not. |
| J14 | HEADER-15P'2.54' | H15-2.54 | Component family was inferred, but package size was not. |
| P1 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P2 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P3 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P4 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P5 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P6 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P7 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P8 | MARK-1.0'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| UART0 | DIP GROVE | HW4-2.0 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
