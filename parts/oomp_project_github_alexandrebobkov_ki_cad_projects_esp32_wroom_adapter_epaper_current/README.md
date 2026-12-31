# esp32-wroom-adapter-2-ePaper/esp32-wroom-adapter-epaper

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_epaper_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_epaper_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **15 of 33 eligible references (45.5%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 34 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable. The match total includes 4 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| H1, H2, H5, H6 | 4 | [`mechanical_mounting_hole_3_2_mm_round_plated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_plated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3 | 2 | [`electronic_resistor_1206_5100_ohm`](https://oom.lt/electronic_resistor_1206_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4, R5, R6, R7, R8, R9 | 6 | [`electronic_resistor_1206_3300_ohm`](https://oom.lt/electronic_resistor_1206_3300_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U1 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_3_3_volt_sot_223_3_advanced_monolithic_systems_ams1117_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C2 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C3 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| J2 | I2C | Alexander Footprint Library:Conn_I2C_3 | Component family was inferred, but package size was not. |
| J4 | e-Paper | Alexander Footprint Library:Conn_ePaper | Component family was inferred, but package size was not. |
| J5 | USB-C | Alexander Footprint Library:USB-C MOLEX 2171750001 | Component family was inferred, but package size was not. |
| J6 | UART | Alexander Footprint Library:Conn_UART | Component family was inferred, but package size was not. |
| J7 | ~ | Alexander Footprints Library:ESP32_PADS_VN-VP | No supported OOMP component family could be inferred. |
| J8 | ~ | Alexander Footprint Library:ESP32-WROOM-Adapter-Socket-Universal | No supported OOMP component family could be inferred. |
| J10 | Barrel_Jack | Connector_BarrelJack:BarrelJack_Horizontal | No supported OOMP component family could be inferred. |
| LED1 | LED-RED-GREEN-B1552USUG20D | Alexander Footprint Library:B1552_HVK-M | Component family was inferred, but package size was not. |
| LED2 | LED-RED-GREEN-B1552USUG20D | Alexander Footprint Library:B1552_HVK-M | Component family was inferred, but package size was not. |
| Q1 | MOSFET-N-2CH-SSF6670 | Alexander Footprint Library:MOSFET-NP-SSF6670-SOP-8_3.9x4.9mm | Component family was inferred, but package size was not. |
| Q4 | MOSFET-N-2CH-DMT3020 | Alexander Footprint Library:MOSFET-N-2CH-DMT3020-SO-8 | Component family was inferred, but package size was not. |
| TP1 | GND | Alexander Footprints Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| TP2 | TP1 | Alexander Footprints Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| U2 | AMS1117-5.0 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U3 | ~ | Alexander Footprint Library:BME280_BMP280_I2C | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)
