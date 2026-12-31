# Production/prod_esp32-wroom-table-lights/esp32-wroom-table-lights

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_table_lights_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_table_lights_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **8 of 25 eligible references (32.0%)**. Those matches cover 7 distinct catalogue entries. The matcher excluded 17 other references. The PCB contains 68 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H2 | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q1 | 1 | [`electronic_transistor_sot_23_bipolar_npn`](https://oom.lt/electronic_transistor_sot_23_bipolar_npn) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_470_ohm`](https://oom.lt/electronic_resistor_1206_470_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R5 | 2 | [`electronic_resistor_1206_10_ohm`](https://oom.lt/electronic_resistor_1206_10_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_1206_1000_ohm`](https://oom.lt/electronic_resistor_1206_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8 | 1 | [`electronic_resistor_1206_1000000_ohm`](https://oom.lt/electronic_resistor_1206_1000000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U6 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_advanced_monolithic_systems_ams1117_5`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_5_volt_sot_223_3_advanced_monolithic_systems_ams1117_5) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BRD2 | ~ | Alexander Footprint Library:Circle-44R | No supported OOMP component family could be inferred. |
| C8 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C9 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C10 | 1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C11 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C12 | 10uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C13 | 0.1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| C14 | 0.1uF | Capacitor_SMD:CP_Elec_3x5.3 | Component family was inferred, but package size was not. |
| D5 | LED-5050 | Alexander Footprint Library:LED_5050-6 | The exact normalized component is not present in the OOMP parts directory. |
| D6 | 5050 | LED_SMD:LED_1210_3225Metric_Pad1.42x2.65mm_HandSolder | The exact normalized component is not present in the OOMP parts directory. |
| D7 | D | Diode_SMD:D_1206_3216Metric_Pad1.42x1.75mm_HandSolder | The component value could not be normalized into an OOMP ID. |
| D8 | LED_8mm | LED_THT:LED_D8.0mm | Component family was inferred, but package size was not. |
| J1 | I2C | Alexander Footprint Library:Conn_I2C | Component family was inferred, but package size was not. |
| J3 | PWR | Connector_PinSocket_2.54mm:PinSocket_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R7 | A1050 | OptoDevice:R_LDR_D6.4mm_P3.4mm_Vertical | Component family was inferred, but package size was not. |
| U4 | ESP32-C3 SuperMini | Alexander Footprint Library:ESP32-C3_SuperMini | No supported OOMP component family could be inferred. |
| U5 | AMS1117-3V3 | Alexander Footprint Library:AMS1117 SOT-223 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)
