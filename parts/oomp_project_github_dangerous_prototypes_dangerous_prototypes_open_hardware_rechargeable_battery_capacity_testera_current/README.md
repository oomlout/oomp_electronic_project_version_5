# Rechargeable_battery_capacity_tester_shield/Hardware/Rechargeable battery capacity tester v1a

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_rechargeable_battery_capacity_testera_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dangerous_prototypes_dangerous_prototypes_open_hardware_rechargeable_battery_capacity_testera_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **18 of 34 eligible references (52.9%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 42 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| R1 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R8, R13 | 3 | [`electronic_resistor_0603_2000000_ohm`](https://oom.lt/electronic_resistor_0603_2000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R17 | 1 | [`electronic_resistor_0603_180_ohm`](https://oom.lt/electronic_resistor_0603_180_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R18, R20, R22, R24, R26, R28 | 6 | [`electronic_resistor_0603_1800_ohm`](https://oom.lt/electronic_resistor_0603_1800_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R19, R21, R23, R25, R27, R29 | 6 | [`electronic_resistor_0603_3300_ohm`](https://oom.lt/electronic_resistor_0603_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R30 | 1 | [`electronic_resistor_0603_30_ohm`](https://oom.lt/electronic_resistor_0603_30_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ARDUINO1 | CON_ARDUINO | CON_ARDUINO | No supported OOMP component family could be inferred. |
| BATT-1 | CON_TERMINAL_BLOCK_02-5MM | TERMINAL_BLOCK_2P_5 | No supported OOMP component family could be inferred. |
| BATT-2 | CON_TERMINAL_BLOCK_02-5MM | TERMINAL_BLOCK_2P_5 | No supported OOMP component family could be inferred. |
| BATT-3 | CON_TERMINAL_BLOCK_02-5MM | TERMINAL_BLOCK_2P_5 | No supported OOMP component family could be inferred. |
| BUTTON1 | SW_TACT_4P | SW_TACT_SMALL | No supported OOMP component family could be inferred. |
| J1 | CON_JST_2PIN-PTH | CON_JST_2PIN | No supported OOMP component family could be inferred. |
| J3 | CON_HEADER_1X08-PTH | M1X8 | Component family was inferred, but package size was not. |
| J5 | CON_HEADER_1X08-PTH | M1X8 | Component family was inferred, but package size was not. |
| Q1 | IRL3103S | D2PAK | Component family was inferred, but package size was not. |
| Q2 | IRL3103S | D2PAK | Component family was inferred, but package size was not. |
| Q3 | IRL3103S | D2PAK | Component family was inferred, but package size was not. |
| Q4 | BS170 500mA max | SOT-23 | Component family was inferred, but package size was not. |
| R2 | 2.5R 9W | KH214-8 | Component family was inferred, but package size was not. |
| R4 | 2.5R 9W | KH214-8 | Component family was inferred, but package size was not. |
| R5 | 2.5R 9W | KH214-8 | Component family was inferred, but package size was not. |
| SP1 | AL60P | AL60P | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/DangerousPrototypes/dangerous-prototypes-open-hardware)
