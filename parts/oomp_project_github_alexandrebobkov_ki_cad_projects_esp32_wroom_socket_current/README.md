# esp32-wroom-socket-v3

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_socket_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_socket_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **11 of 34 eligible references (32.4%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 27 other references. The PCB contains 37 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J5, J10, J11, J14, J15, J16, J17, J18, J19 | 9 | [`electronic_connector_header_2_54_mm_pitch_through_hole_1_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_1_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BRD_15x1 | BreadBoard_15x12 | Alexander Footprints Library:BreadBoard_15x12 | No supported OOMP component family could be inferred. |
| C1 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C2 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C3 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| D1 | LED | LED_SMD:LED_2010_5025Metric_Pad1.52x2.65mm_HandSolder | Component family was inferred, but package size was not. |
| D2 | LED | LED_SMD:LED_2010_5025Metric_Pad1.52x2.65mm_HandSolder | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| H3 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| H4 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| J2 | I2C | Alexander Footprints Library:Conn_I2C_3 | Component family was inferred, but package size was not. |
| J3 | I2C | Alexander Footprints Library:Conn_I2C_3 | Component family was inferred, but package size was not. |
| J4 | e-Paper | Alexander Footprints Library:Conn_ePaper | Component family was inferred, but package size was not. |
| J6 | UART | Alexander Footprints Library:Conn_UART | Component family was inferred, but package size was not. |
| J7 | ~ | Alexander Footprints Library:ESP32_PADS_VN-VP | No supported OOMP component family could be inferred. |
| J8 | ~ | Alexander Footprints Library:ESP32-WROOM-Adapter-Socket | No supported OOMP component family could be inferred. |
| J9 | Conn_01x04_Socket | Alexander Footprints Library:Conn_Terminal_4_Large | Component family was inferred, but package size was not. |
| J13 | Conn_01x04_Socket | Alexander Footprints Library:Conn_Terminal_4_Large | Component family was inferred, but package size was not. |
| K1 | Relay_DPDT | Relay_THT:Relay_DPDT_Finder_30.22 | No supported OOMP component family could be inferred. |
| K5 | Relay_DPDT | Relay_THT:Relay_DPDT_Finder_30.22 | No supported OOMP component family could be inferred. |
| U2 | MAX1726EUK50 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U3 | MAX1726EUK33 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U4 | 4N35 | Package_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |
| U6 | 4N35 | Package_DIP:DIP-6_W7.62mm | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md) / [Example 60](../board_pattern_mcu_esp32/example/example_0060/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [~](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 107](../functional_block_controller_microcontroller_esp32/example/example_0107/README.md) | J7 |
| [~](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 108](../functional_block_controller_microcontroller_esp32/example/example_0108/README.md) | J8 |
| [Relay_DPDT](oomp_normalized/presentation/modules/B3.svg) | [functional_block_drive_relay](../functional_block_drive_relay/README.md) / [Example 19](../functional_block_drive_relay/example/example_0019/README.md) | K1 |
| [Relay_DPDT](oomp_normalized/presentation/modules/B4.svg) | [functional_block_drive_relay](../functional_block_drive_relay/README.md) / [Example 20](../functional_block_drive_relay/example/example_0020/README.md) | K5 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2128](../functional_block_analog_capacitor/example/example_2128/README.md) | C3 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2624](../functional_block_analog_rail_bias/example/example_2624/README.md) | R1 |
| [Contact](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) / [Example 666](../functional_block_connector_contact/example/example_0666/README.md) | J6 |
| [Header](oomp_normalized/presentation/modules/B8.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3382](../functional_block_connector_header/example/example_3382/README.md) | J13 |
| [Header](oomp_normalized/presentation/modules/B9.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3396](../functional_block_connector_header/example/example_3396/README.md) | J9 |
| [Header](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3383](../functional_block_connector_header/example/example_3383/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3384](../functional_block_connector_header/example/example_3384/README.md) | J3 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3385](../functional_block_connector_header/example/example_3385/README.md) | J14 |
| [Header](oomp_normalized/presentation/modules/B13.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3386](../functional_block_connector_header/example/example_3386/README.md) | J15 |
| [Header](oomp_normalized/presentation/modules/B14.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3387](../functional_block_connector_header/example/example_3387/README.md) | J17 |
| [Header](oomp_normalized/presentation/modules/B15.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3388](../functional_block_connector_header/example/example_3388/README.md) | J16 |
| [Header](oomp_normalized/presentation/modules/B16.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3389](../functional_block_connector_header/example/example_3389/README.md) | J11 |
| [Header](oomp_normalized/presentation/modules/B17.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3390](../functional_block_connector_header/example/example_3390/README.md) | J19 |
| [Header](oomp_normalized/presentation/modules/B18.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3391](../functional_block_connector_header/example/example_3391/README.md) | J18 |
| [Header](oomp_normalized/presentation/modules/B19.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3392](../functional_block_connector_header/example/example_3392/README.md) | J10 |
| [Header](oomp_normalized/presentation/modules/B20.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3393](../functional_block_connector_header/example/example_3393/README.md) | J5 |
| [Header](oomp_normalized/presentation/modules/B21.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3394](../functional_block_connector_header/example/example_3394/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B22.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3395](../functional_block_connector_header/example/example_3395/README.md) | J4 |
| [Status](oomp_normalized/presentation/modules/B23.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 495](../functional_block_indicator_status/example/example_0495/README.md) | D1 |
| [Status](oomp_normalized/presentation/modules/B24.svg) | [functional_block_indicator_status](../functional_block_indicator_status/README.md) / [Example 496](../functional_block_indicator_status/example/example_0496/README.md) | D2 |
| [Bypass](oomp_normalized/presentation/modules/B25.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1545](../functional_block_power_supply_bypass/example/example_1545/README.md) | C1 |
| [Bypass](oomp_normalized/presentation/modules/B26.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1546](../functional_block_power_supply_bypass/example/example_1546/README.md) | C2 |
| [Contact](oomp_normalized/presentation/modules/B27.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1357](../functional_block_test_contact/example/example_1357/README.md) | TP2 |
| [Contact](oomp_normalized/presentation/modules/B28.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1358](../functional_block_test_contact/example/example_1358/README.md) | TP1 |
| [4N35](oomp_normalized/presentation/modules/B29.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 467](../functional_block_unresolved_device/example/example_0467/README.md) | U4 |
| [4N35](oomp_normalized/presentation/modules/B30.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 468](../functional_block_unresolved_device/example/example_0468/README.md) | U6 |
| [BreadBoard_15x12](oomp_normalized/presentation/modules/B31.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 469](../functional_block_unresolved_device/example/example_0469/README.md) | BRD_15x1 |
| [MAX1726EUK33](oomp_normalized/presentation/modules/B32.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 470](../functional_block_unresolved_device/example/example_0470/README.md) | U3 |
| [MAX1726EUK50](oomp_normalized/presentation/modules/B33.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 471](../functional_block_unresolved_device/example/example_0471/README.md) | U2 |
| [MountingHole](oomp_normalized/presentation/modules/B34.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 472](../functional_block_unresolved_device/example/example_0472/README.md) | H1 |
| [MountingHole](oomp_normalized/presentation/modules/B35.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 473](../functional_block_unresolved_device/example/example_0473/README.md) | H3 |
| [MountingHole](oomp_normalized/presentation/modules/B36.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 474](../functional_block_unresolved_device/example/example_0474/README.md) | H4 |

[Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

**Review required.** Confirm functional roles, device identity and assembly options from the source.

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_socket_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 11 placements, 0 missing models and 0 placements to review. 24 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_socket_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_socket_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP32. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

36 blocks · 130 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
