# OpenBikeSensor/OpenBikeSensor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_openbikesensor_open_bike_sensor_pcb_board_open_bike_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_openbikesensor_open_bike_sensor_pcb_board_open_bike_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **5 of 24 eligible references (20.8%)**. Those matches cover 4 distinct catalogue entries. The matcher excluded 35 other references. The PCB contains 33 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0805_1200_ohm`](https://oom.lt/electronic_resistor_0805_1200_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3 | 1 | [`electronic_resistor_0805_10000_ohm`](https://oom.lt/electronic_resistor_0805_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0805_150000_ohm`](https://oom.lt/electronic_resistor_0805_150000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C2 | 22u | OpenBikeSensor:CP_Radial_D4.0mm_P1.50mm | Component family was inferred, but package size was not. |
| C3 | 22u | OpenBikeSensor:CP_Radial_D4.0mm_P1.50mm | Component family was inferred, but package size was not. |
| D1 | SB560 | Diode_THT:D_DO-201AD_P5.08mm_Vertical_KathodeUp | Component family was inferred, but package size was not. |
| F1 | Polyfuse | OpenBikeSensor:Fuse | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3.5mm | Component family was inferred, but package size was not. |
| H2 | MountingHole | MountingHole:MountingHole_3.5mm | Component family was inferred, but package size was not. |
| H3 | MountingHole | MountingHole:MountingHole_3.5mm | Component family was inferred, but package size was not. |
| J1 | Battery | OpenBikeSensor:Connector_1x02 | Component family was inferred, but package size was not. |
| J2 | On/Off | OpenBikeSensor:Connector_1x02_Switch | Component family was inferred, but package size was not. |
| J3 | Display Cable | OpenBikeSensor:Connector_1x05_Display | Component family was inferred, but package size was not. |
| J4 | Add-ons | OpenBikeSensor:Connector_1x07 | Component family was inferred, but package size was not. |
| M1 | ESP32 WROOM 30-Pin | OpenBikeSensor:ESP32_WROOM_30_SMD | No supported OOMP component family could be inferred. |
| M2 | LIPoChargerwithProtection | OpenBikeSensor:BATTERY-CHARGER-LI-PROT | No supported OOMP component family could be inferred. |
| M3 | DCDC_fix | OpenBikeSensor:MT3608_SEPIC_DCDC_SMD | No supported OOMP component family could be inferred. |
| M4 | SD | OpenBikeSensor:Connector_1x06 | No supported OOMP component family could be inferred. |
| M5 | GPS | OpenBikeSensor:Connector_1x04 | No supported OOMP component family could be inferred. |
| R5 | 300k | OpenBikeSensor:Resistor_Combined_THT3_SMD0805 | The exact normalized component is not present in the OOMP parts directory. |
| S1 | Sensor 1 | OpenBikeSensor:Connector_1x04 | No supported OOMP component family could be inferred. |
| S2 | Sensor 2 | OpenBikeSensor:Connector_1x04 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/openbikesensor/OpenBikeSensor_PCB_Board)
