# Eagle/INTRO Robot Shield/INTRO Robot Shield

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_erich_styger_mcuoneclipse_intro_robot_shield_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_erich_styger_mcuoneclipse_intro_robot_shield_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **23 of 37 eligible references (62.2%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 39 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C4, C6, C7, C10, C11, C12, C13, C14, C15, C16, C17, C19, C20 | 15 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C5, C8, C9, C18 | 5 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3 | 2 | [`electronic_resistor_0805_15000_ohm`](https://oom.lt/electronic_resistor_0805_15000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2 | 1 | [`electronic_resistor_0805_27000_ohm`](https://oom.lt/electronic_resistor_0805_27000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| U1 | PCA9554ATSSOP16 | TSSOP16 | No supported OOMP component family could be inferred. |
| X1 | ARDUINO_PINOUT | ARDUINO_PINOUT_INNER_LABEL | No supported OOMP component family could be inferred. |
| X2 | HC-SR04 | HC-SR04_FOOTPRINT | No supported OOMP component family could be inferred. |
| X3 | NRF24L01_MODULE | NRF24L01_MODULE_FOOTPRINT | No supported OOMP component family could be inferred. |
| X4 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X5 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X6 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X7 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X8 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X9 | POLOLU_DIST_PROX_SENS | POLOLU_DIST_PROX_SENS_FOOTPRINT | No supported OOMP component family could be inferred. |
| X10 | BLUETOOTH_BOARD | BT_BOARD_FOOTPRINT | No supported OOMP component family could be inferred. |
| X11 | I2C_HEADER | I2C_HEADER_FOOTPRINT | No supported OOMP component family could be inferred. |
| X12 | IOEXP | CONNECTORS_STIFTLEISTE_1X4_2.54 | No supported OOMP component family could be inferred. |
| X13 | IOEXP | CONNECTORS_STIFTLEISTE_1X5_2.54 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/ErichStyger/mcuoneclipse)
