# pkg/cnc/machines/voron_0/boards/main/latest/board

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_main_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_dennisss_dacha_main_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 25 eligible references (32.0%)**. Those matches cover 5 distinct catalogue entries. The matcher excluded 43 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138`](https://oom.lt/electronic_transistor_sot_23_mosfet_n_channel_enhancement_mode_50_volt_220_milliamp_onsemi_bss138) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R4 | 2 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R5 | 3 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | BED_BOARD | Connector_JST:JST_PH_S3B-PH-K_1x03_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J2 | MOTOR1 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J3 | POWER_24V | Connector_Molex:Molex_Micro-Fit_3.0_43650-0210_1x02-1MP_P3.00mm_Horizontal | Component family was inferred, but package size was not. |
| J4 | BED_RELAY | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J6 | MOTOR2 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J7 | MOTOR3 | Connector_JST:JST_XH_B4B-XH-A_1x04_P2.50mm_Vertical | Component family was inferred, but package size was not. |
| J8 | AIR_FILTER_FAN | Connector_JST:JST_PH_B3B-PH-K_1x03_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J9 | FILAMENT_SENSOR | Connector_JST:JST_PH_S2B-PH-K_1x02_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| J10 | CHASSIS_FAN1 | Connector_JST:JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J11 | CHASSIS_FAN2 | Connector_JST:JST_PH_B4B-PH-K_1x04_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J12 | WIPER_SERVO | Connector_JST:JST_PH_S3B-PH-K_1x03_P2.00mm_Horizontal | Component family was inferred, but package size was not. |
| Q2 | AO3400A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| U1 | SILENT_STEP_STICK | Components:SILENT_STEP_STICK | No supported OOMP component family could be inferred. |
| U2 | NRF52840_ITSY_BITSY | Components:NRF52840_ITSY_BITSY | No supported OOMP component family could be inferred. |
| U3 | SN74AHCT125DR | SN74AHCT125DR:SOIC127P600X175-14N | No supported OOMP component family could be inferred. |
| U4 | SILENT_STEP_STICK | Components:SILENT_STEP_STICK | No supported OOMP component family could be inferred. |
| U5 | SILENT_STEP_STICK | Components:SILENT_STEP_STICK | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/dennisss/dacha)
