# Node/v1.0/Grove - Node v1.0

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_node_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_node_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **22 of 52 eligible references (42.3%)**. Those matches cover 10 distinct catalogue entries. The matcher excluded 25 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C7, C8, C9 | 5 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C6 | 2 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5 | 1 | [`electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb`](https://oom.lt/electronic_connector_micro_usb_surface_mount_9_pin_rocketscream_micro_usb) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| PWR0 | 1 | [`electronic_led_0402_green`](https://oom.lt/electronic_led_0402_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R7, R8, R13 | 5 | [`electronic_resistor_0402_12000_ohm`](https://oom.lt/electronic_resistor_0402_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R15 | 2 | [`electronic_resistor_0402_10000000_ohm`](https://oom.lt/electronic_resistor_0402_10000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R16 | 2 | [`electronic_resistor_0402_2200000_ohm`](https://oom.lt/electronic_resistor_0402_2200000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R9 | 1 | [`electronic_resistor_0402_47000_ohm`](https://oom.lt/electronic_resistor_0402_47000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11, R12 | 2 | [`electronic_resistor_0402_470_ohm`](https://oom.lt/electronic_resistor_0402_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| RED0 | 1 | [`electronic_led_0402_red`](https://oom.lt/electronic_led_0402_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BAT0 | JST 1.0 / 341023001 | JST-SMD-2P-1.0-90D | No supported OOMP component family could be inferred. |
| BLE1 | BLE Micro | SEEED_BLE_MODULE_PAD | No supported OOMP component family could be inferred. |
| C3 | 22uF_10V | AVX-A | Component family was inferred, but package size was not. |
| C4 | DNP/100nF | C0402 | The component value could not be normalized into an OOMP ID. |
| D1 | 1N4448WT | SOD523 | The exact normalized component is not present in the OOMP parts directory. |
| D2 | 1N4448WT | SOD523 | The exact normalized component is not present in the OOMP parts directory. |
| GND0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| J3 | SMD Grove | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| J4 | SMD Grove | 4P-SMD-2.0 | No supported OOMP component family could be inferred. |
| L1 | 3.3uH | L3015 | Component family was inferred, but package size was not. |
| P1 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| P2 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| P3 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| P4 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| P5 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P6 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P7 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P8 | PAD-MARK'ANNULAR' | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| Q1 | CJ2305 | SOT23 | Component family was inferred, but package size was not. |
| Q2 | FDFMA2P853 | 6P-SMD-W_-HEAT | Component family was inferred, but package size was not. |
| Q3 | MMBT3904LT1G | SOT-23 | Component family was inferred, but package size was not. |
| R5 | DNP/10k | R0402 | The component value could not be normalized into an OOMP ID. |
| R6 | DNP/10k | R0402 | The component value could not be normalized into an OOMP ID. |
| R10 | 25.5k_1% | R0402 | The exact normalized component is not present in the OOMP parts directory. |
| R14 | 115k_1% | R0402 | The exact normalized component is not present in the OOMP parts directory. |
| SW1 | BUTTON-3P-TS-1102 | 3P-1.5-L4.5_W2.9_H4.5-2.8MM | No supported OOMP component family could be inferred. |
| T_BAT0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |
| U1 | ETA3406 | SOT23-5 | No supported OOMP component family could be inferred. |
| U2 | CN3065-DFN8 | DFN8 | No supported OOMP component family could be inferred. |
| VUSB0 | PAD-TEST-POINT'4545' | TP_4545 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
