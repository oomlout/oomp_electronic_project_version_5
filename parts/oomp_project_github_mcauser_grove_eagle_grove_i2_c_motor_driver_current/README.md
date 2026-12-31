# I2C Motor Driver/v1.2/Grove - I2C Motor Driver

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_i2_c_motor_driver_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_mcauser_grove_eagle_grove_i2_c_motor_driver_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **19 of 45 eligible references (42.2%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 6 other references. The PCB contains 51 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C3, C4, C7, C10 | 4 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IN1, IN3, RST0 | 3 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| IN2, IN4, POWER0 | 3 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R3, R4, R5, R6, R9 | 6 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R10 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U$1 | 1 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 22uF_25V | AVX-C | Component family was inferred, but package size was not. |
| C2 | 16V_22uF | AVX-B | Component family was inferred, but package size was not. |
| C8 | 22uF_25V | AVX-C | Component family was inferred, but package size was not. |
| D1 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D2 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D3 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D4 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D5 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D6 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D7 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D8 | LL4148 | SOD123 | The component value could not be normalized into an OOMP ID. |
| D9 | IN4007 | D2010@1 | Component family was inferred, but package size was not. |
| I2C0 | TWIG_2.0 | 2.0_1X4 | No supported OOMP component family could be inferred. |
| IC1 | MEGA8-AI | TQFP32-08 | No supported OOMP component family could be inferred. |
| J1 | CON2 | CON2 | No supported OOMP component family could be inferred. |
| J2 | HEADER-2X3P-60/35MIL | 2X3P-2.54-65_35MIL | Component family was inferred, but package size was not. |
| J3 | 2.54_1X4P_DD | CK_1X4 | No supported OOMP component family could be inferred. |
| J4 | HEADER_1X2_2.54_2.54 | 65_35 | Component family was inferred, but package size was not. |
| J5 | CON2 | CON2 | No supported OOMP component family could be inferred. |
| J6 | CON2 | CON2 | No supported OOMP component family could be inferred. |
| P1 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| P2 | PAD-MARK | ROUND-MARK-1.0 | No supported OOMP component family could be inferred. |
| RESET0 | 008-BOTTON_2P_SMD | BOTTON_1 | Component family was inferred, but package size was not. |
| SW1 | SWITCH-KM-04'KM-04' | 8P-SMD-11.8X6.8X3.3H | No supported OOMP component family could be inferred. |
| U1 | L298N | POWERSO20 | No supported OOMP component family could be inferred. |
| U2 | 78M05-TO252 | TO252 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/mcauser/Grove-Eagle)
