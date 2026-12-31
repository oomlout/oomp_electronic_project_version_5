# devices/tracker/KiCad/tracker_v1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_angelnu_lorawan_sensor_tracker_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_angelnu_lorawan_sensor_tracker_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **21 of 41 eligible references (51.2%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 28 other references. The PCB contains 45 footprints. Assembly placement coverage is unavailable. The match total includes 5 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_pico_farad`](https://oom.lt/electronic_capacitor_0805_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3, C4, C5, C6, C7, C9, C12 | 7 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C10 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C11 | 1 | [`electronic_capacitor_0805_10_micro_farad`](https://oom.lt/electronic_capacitor_0805_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2, H3, H4, H5 | 5 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_0805_12000_ohm`](https://oom.lt/electronic_resistor_0805_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U4 | 1 | [`electronic_sensor_accelerometer_lga_16_st_lis3dhtr`](https://oom.lt/electronic_sensor_accelerometer_lga_16_st_lis3dhtr) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AE1 | Antenna_Chip | RF_Antenna:Texas_SWRA416_868MHz_915MHz | No supported OOMP component family could be inferred. |
| BOOT1 | BOOT | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| BT1 | Battery_Cell | Battery:BatteryHolder_HALJIA_2xAA | No supported OOMP component family could be inferred. |
| FB1 | Ferrite_Bead_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_01x06_Male | Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x09_Male | Connector_PinSocket_2.54mm:PinSocket_1x15_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| Q1 | AO3401A | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| RA0 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RA1 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RA8 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RA9 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RA15 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RB3 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RB4 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RB5 | PU | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| RESET1 | RESET | Button_Switch_SMD:SW_SPST_TL3342 | Component family was inferred, but package size was not. |
| U1 | STM32L412KB | Package_QFP:LQFP-32_7x7mm_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | RFM95W-868S2 | RF_Module:HOPERF_RFM9XW_SMD | No supported OOMP component family could be inferred. |
| U3 | ublox_SAM-M8Q | RF_GPS:ublox_SAM-M8Q_HandSolder_plane | No supported OOMP component family could be inferred. |
| Y1 | 32KHz | Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/angelnu/LorawanSensor)
