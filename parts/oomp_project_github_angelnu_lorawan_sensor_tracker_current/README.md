# tracker_v1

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


<!-- square:start -->
## Inside the board

[board_pattern_radio_lora](../board_pattern_radio_lora/README.md) / [Example 10](../board_pattern_radio_lora/example/example_0010/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) / [Example 1035](../functional_block_indicator_activity/example/example_1035/README.md) | D1, R3 |
| [STM32L412KB](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_stm32l412kb](../functional_block_controller_microcontroller_stm32l412kb/README.md) / [Example 1](../functional_block_controller_microcontroller_stm32l412kb/example/example_0001/README.md) | U1, C6, C9 |
| [LIS3DH](oomp_normalized/presentation/modules/B3.svg) | [functional_block_sensor_motion_lis3dh](../functional_block_sensor_motion_lis3dh/README.md) / [Example 16](../functional_block_sensor_motion_lis3dh/example/example_0016/README.md) | U4, C3 |
| [Capacitors · VDDA](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 1956](../functional_block_analog_capacitor/example/example_1956/README.md) | C8, C7 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 1957](../functional_block_analog_capacitor/example/example_1957/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 1958](../functional_block_analog_capacitor/example/example_1958/README.md) | C2 |
| [Capacitor](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2147](../functional_block_analog_capacitor/example/example_2147/README.md) | C12 |
| [Capacitor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 1959](../functional_block_analog_capacitor/example/example_1959/README.md) | C4 |
| [Rail bias](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2368](../functional_block_analog_rail_bias/example/example_2368/README.md) | R7 |
| [Transistor](oomp_normalized/presentation/modules/B10.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) / [Example 507](../functional_block_analog_transistor/example/example_0507/README.md) | Q1 |
| [Crystal](oomp_normalized/presentation/modules/B11.svg) | [functional_block_clock_crystal](../functional_block_clock_crystal/README.md) / [Example 214](../functional_block_clock_crystal/example/example_0214/README.md) | Y1 |
| [Radio](oomp_normalized/presentation/modules/B12.svg) | [functional_block_communication_radio](../functional_block_communication_radio/README.md) / [Example 31](../functional_block_communication_radio/example/example_0031/README.md) | U2 |
| [Strap](oomp_normalized/presentation/modules/B13.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) / [Example 1236](../functional_block_configuration_strap/example/example_1236/README.md) | JPC0 |
| [Strap](oomp_normalized/presentation/modules/B14.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) / [Example 1237](../functional_block_configuration_strap/example/example_1237/README.md) | JPC3 |
| [Strap](oomp_normalized/presentation/modules/B15.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) / [Example 1238](../functional_block_configuration_strap/example/example_1238/README.md) | JPO0 |
| [Strap](oomp_normalized/presentation/modules/B16.svg) | [functional_block_configuration_strap](../functional_block_configuration_strap/README.md) / [Example 1239](../functional_block_configuration_strap/example/example_1239/README.md) | JPO3 |
| [Contact](oomp_normalized/presentation/modules/B17.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) / [Example 677](../functional_block_connector_contact/example/example_0677/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B18.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3405](../functional_block_connector_header/example/example_3405/README.md) | J1 |
| [Switch](oomp_normalized/presentation/modules/B19.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) / [Example 778](../functional_block_input_switch/example/example_0778/README.md) | BOOT1 |
| [Bypass · +3V3](oomp_normalized/presentation/modules/B20.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1553](../functional_block_power_supply_bypass/example/example_1553/README.md) | C10, C11, C5 |
| [Ferrite](oomp_normalized/presentation/modules/B21.svg) | [functional_block_power_supply_ferrite](../functional_block_power_supply_ferrite/README.md) / [Example 167](../functional_block_power_supply_ferrite/example/example_0167/README.md) | FB1 |
| [Reset](oomp_normalized/presentation/modules/B22.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) / [Example 233](../functional_block_programming_reset/example/example_0233/README.md) | RESET1 |
| [Antenna_Chip](oomp_normalized/presentation/modules/B23.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 486](../functional_block_unresolved_device/example/example_0486/README.md) | AE1 |
| [Battery_Cell](oomp_normalized/presentation/modules/B24.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 487](../functional_block_unresolved_device/example/example_0487/README.md) | BT1 |
| [PU](oomp_normalized/presentation/modules/B25.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 488](../functional_block_unresolved_device/example/example_0488/README.md) | RA0 |
| [PU](oomp_normalized/presentation/modules/B26.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 489](../functional_block_unresolved_device/example/example_0489/README.md) | RA1 |
| [PU](oomp_normalized/presentation/modules/B27.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 490](../functional_block_unresolved_device/example/example_0490/README.md) | RA15 |
| [PU](oomp_normalized/presentation/modules/B28.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 491](../functional_block_unresolved_device/example/example_0491/README.md) | RA8 |
| [PU](oomp_normalized/presentation/modules/B29.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 492](../functional_block_unresolved_device/example/example_0492/README.md) | RA9 |
| [PU](oomp_normalized/presentation/modules/B30.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 493](../functional_block_unresolved_device/example/example_0493/README.md) | RB3 |
| [PU](oomp_normalized/presentation/modules/B31.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 494](../functional_block_unresolved_device/example/example_0494/README.md) | RB4 |
| [PU](oomp_normalized/presentation/modules/B32.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 495](../functional_block_unresolved_device/example/example_0495/README.md) | RB5 |
| [ublox_SAM-M8Q](oomp_normalized/presentation/modules/B33.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 496](../functional_block_unresolved_device/example/example_0496/README.md) | U3 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 333d283c6b](https://github.com/angelnu/LorawanSensor/tree/333d283c6be5dca27425b8ab5e4768c4795e1b8f) · [Source manifest](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_tracker_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 16 placements, 0 missing models and 0 placements to review. 20 footprints remain unmatched.

Original design from [angelnu/LorawanSensor](https://github.com/angelnu/LorawanSensor). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_tracker_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_tracker_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_tracker_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including RFM9. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

33 blocks · 173 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
