# esp32-wroom-adapter-epaper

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


<!-- square:start -->
## Inside the board

[board_pattern_display_e_paper](../board_pattern_display_e_paper/README.md) / [Example 17](../board_pattern_display_e_paper/example/example_0017/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [~](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 97](../functional_block_controller_microcontroller_esp32/example/example_0097/README.md) | J7 |
| [~](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 98](../functional_block_controller_microcontroller_esp32/example/example_0098/README.md) | J8 |
| [AMS1117-3.3](oomp_normalized/presentation/modules/B3.svg) | [functional_block_power_supply_linear_regulator_ams1117](../functional_block_power_supply_linear_regulator_ams1117/README.md) / [Example 17](../functional_block_power_supply_linear_regulator_ams1117/example/example_0017/README.md) | U1, C2 |
| [AMS1117-5.0](oomp_normalized/presentation/modules/B4.svg) | [functional_block_power_supply_linear_regulator_ams1117](../functional_block_power_supply_linear_regulator_ams1117/README.md) / [Example 18](../functional_block_power_supply_linear_regulator_ams1117/example/example_0018/README.md) | U2 |
| [~](oomp_normalized/presentation/modules/B5.svg) | [functional_block_sensor_environmental](../functional_block_sensor_environmental/README.md) / [Example 14](../functional_block_sensor_environmental/example/example_0014/README.md) | U3 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2613](../functional_block_analog_rail_bias/example/example_2613/README.md) | R1 |
| [Rail bias](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2617](../functional_block_analog_rail_bias/example/example_2617/README.md) | R4 |
| [Rail bias](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2618](../functional_block_analog_rail_bias/example/example_2618/README.md) | R5 |
| [Rail bias](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2619](../functional_block_analog_rail_bias/example/example_2619/README.md) | R8 |
| [Rail bias](oomp_normalized/presentation/modules/B10.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2614](../functional_block_analog_rail_bias/example/example_2614/README.md) | R9 |
| [Rail bias](oomp_normalized/presentation/modules/B11.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2615](../functional_block_analog_rail_bias/example/example_2615/README.md) | R2 |
| [Rail bias](oomp_normalized/presentation/modules/B12.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2616](../functional_block_analog_rail_bias/example/example_2616/README.md) | R3 |
| [Resistor](oomp_normalized/presentation/modules/B13.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) / [Example 1733](../functional_block_analog_resistor/example/example_1733/README.md) | R6 |
| [Resistor](oomp_normalized/presentation/modules/B14.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) / [Example 1734](../functional_block_analog_resistor/example/example_1734/README.md) | R7 |
| [Transistor](oomp_normalized/presentation/modules/B15.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) / [Example 498](../functional_block_analog_transistor/example/example_0498/README.md) | Q4 |
| [Transistor](oomp_normalized/presentation/modules/B16.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) / [Example 499](../functional_block_analog_transistor/example/example_0499/README.md) | Q1 |
| [Transistor](oomp_normalized/presentation/modules/B17.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) / [Example 500](../functional_block_analog_transistor/example/example_0500/README.md) | Q2 |
| [Transistor](oomp_normalized/presentation/modules/B18.svg) | [functional_block_analog_transistor](../functional_block_analog_transistor/README.md) / [Example 501](../functional_block_analog_transistor/example/example_0501/README.md) | Q3 |
| [Contact](oomp_normalized/presentation/modules/B19.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) / [Example 655](../functional_block_connector_contact/example/example_0655/README.md) | J10 |
| [Contact](oomp_normalized/presentation/modules/B20.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) / [Example 656](../functional_block_connector_contact/example/example_0656/README.md) | J6 |
| [Header](oomp_normalized/presentation/modules/B21.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3362](../functional_block_connector_header/example/example_3362/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B22.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3363](../functional_block_connector_header/example/example_3363/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B23.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3364](../functional_block_connector_header/example/example_3364/README.md) | J4 |
| [Usb](oomp_normalized/presentation/modules/B24.svg) | [functional_block_connector_usb](../functional_block_connector_usb/README.md) / [Example 434](../functional_block_connector_usb/example/example_0434/README.md) | J5 |
| [LED · OUTPUT_1](oomp_normalized/presentation/modules/B25.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 491](../functional_block_indicator_status/example/example_0491/README.md) | LED1 |
| [LED · OUTPUT_2](oomp_normalized/presentation/modules/B26.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 492](../functional_block_indicator_status/example/example_0492/README.md) | LED2 |
| [Bypass](oomp_normalized/presentation/modules/B27.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1539](../functional_block_power_supply_bypass/example/example_1539/README.md) | C1 |
| [Bypass](oomp_normalized/presentation/modules/B28.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1540](../functional_block_power_supply_bypass/example/example_1540/README.md) | C3 |
| [Contact](oomp_normalized/presentation/modules/B29.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1353](../functional_block_test_contact/example/example_1353/README.md) | TP1 |
| [Contact](oomp_normalized/presentation/modules/B30.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1354](../functional_block_test_contact/example/example_1354/README.md) | TP2 |
| [MountingHole_M3_3.2mm_Pad](oomp_normalized/presentation/modules/B31.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 438](../functional_block_unresolved_device/example/example_0438/README.md) | H1 |
| [MountingHole_M3_3.2mm_Pad](oomp_normalized/presentation/modules/B32.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 439](../functional_block_unresolved_device/example/example_0439/README.md) | H2 |
| [MountingHole_M3_3.2mm_Pad](oomp_normalized/presentation/modules/B33.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 440](../functional_block_unresolved_device/example/example_0440/README.md) | H5 |
| [MountingHole_M3_3.2mm_Pad](oomp_normalized/presentation/modules/B34.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 441](../functional_block_unresolved_device/example/example_0441/README.md) | H6 |

[Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg)

**Review required.** Confirm functional roles, device identity and assembly options from the source.

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_epaper_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 10 placements, 0 missing models and 1 placements to review. 15 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_epaper_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_epaper_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including e-Paper. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

34 blocks · 135 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
