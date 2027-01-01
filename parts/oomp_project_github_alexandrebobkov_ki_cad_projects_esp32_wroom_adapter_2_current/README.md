# esp32-wroom-adapter-2

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_2_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_2_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **2 of 21 eligible references (9.5%)**. Those matches cover 2 distinct catalogue entries. The matcher excluded 16 other references. The PCB contains 20 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1 | 1 | [`electronic_resistor_1206_10000_ohm`](https://oom.lt/electronic_resistor_1206_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| BRD_15x1 | BreadBoard_15x12 | Alexander Footprints Library:BreadBoard_15x12 | No supported OOMP component family could be inferred. |
| C1 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C2 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| C3 | 1uF | Capacitor_THT:CP_Radial_D4.0mm_P2.00mm | Component family was inferred, but package size was not. |
| H1 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| H2 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| H3 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| H4 | MountingHole | MountingHole:MountingHole_3mm_Pad_TopBottom | No supported OOMP component family could be inferred. |
| J2 | I2C | Alexander Footprints Library:Conn_I2C_3 | Component family was inferred, but package size was not. |
| J3 | I2C | Alexander Footprints Library:Conn_I2C_3 | Component family was inferred, but package size was not. |
| J4 | e-Paper | Alexander Footprints Library:Conn_ePaper | Component family was inferred, but package size was not. |
| J5 | ~ | Alexander Footprints Library:ESP32-WROOM-32D-Interface_2 | No supported OOMP component family could be inferred. |
| J6 | UART | Alexander Footprints Library:Conn_UART | Component family was inferred, but package size was not. |
| J7 | ~ | Alexander Footprints Library:ESP32_PADS_VN-VP | No supported OOMP component family could be inferred. |
| J8 | ~ | Alexander Footprints Library:ESP32-WROOM-Adapter-Socket | No supported OOMP component family could be inferred. |
| TP1 | TP1 | Alexander Footprints Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| TP2 | GND | Alexander Footprints Library:TestPoint_D2.5mm | No supported OOMP component family could be inferred. |
| U2 | MAX1726EUK50 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |
| U3 | MAX1726EUK33 | Package_TO_SOT_SMD:SOT-223-3_TabPin2 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md) / [Example 58](../board_pattern_mcu_esp32/example/example_0058/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [~](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 91](../functional_block_controller_microcontroller_esp32/example/example_0091/README.md) | J5 |
| [~](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 92](../functional_block_controller_microcontroller_esp32/example/example_0092/README.md) | J7 |
| [~](oomp_normalized/presentation/modules/B3.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 93](../functional_block_controller_microcontroller_esp32/example/example_0093/README.md) | J8, C1 |
| [Capacitor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2121](../functional_block_analog_capacitor/example/example_2121/README.md) | C3 |
| [Rail bias](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2612](../functional_block_analog_rail_bias/example/example_2612/README.md) | R1 |
| [Contact](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) / [Example 653](../functional_block_connector_contact/example/example_0653/README.md) | J6 |
| [Header](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3354](../functional_block_connector_header/example/example_3354/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B8.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3356](../functional_block_connector_header/example/example_3356/README.md) | J3 |
| [Header](oomp_normalized/presentation/modules/B9.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3357](../functional_block_connector_header/example/example_3357/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3355](../functional_block_connector_header/example/example_3355/README.md) | J4 |
| [Bypass](oomp_normalized/presentation/modules/B11.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1536](../functional_block_power_supply_bypass/example/example_1536/README.md) | C2 |
| [Contact](oomp_normalized/presentation/modules/B12.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1351](../functional_block_test_contact/example/example_1351/README.md) | TP2 |
| [Contact](oomp_normalized/presentation/modules/B13.svg) | [functional_block_test_contact](../functional_block_test_contact/README.md) / [Example 1352](../functional_block_test_contact/example/example_1352/README.md) | TP1 |
| [BreadBoard_15x12](oomp_normalized/presentation/modules/B14.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 425](../functional_block_unresolved_device/example/example_0425/README.md) | BRD_15x1 |
| [MAX1726EUK33](oomp_normalized/presentation/modules/B15.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 426](../functional_block_unresolved_device/example/example_0426/README.md) | U3 |
| [MAX1726EUK50](oomp_normalized/presentation/modules/B16.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 427](../functional_block_unresolved_device/example/example_0427/README.md) | U2 |
| [MountingHole](oomp_normalized/presentation/modules/B17.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 428](../functional_block_unresolved_device/example/example_0428/README.md) | H1 |
| [MountingHole](oomp_normalized/presentation/modules/B18.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 429](../functional_block_unresolved_device/example/example_0429/README.md) | H3 |
| [MountingHole](oomp_normalized/presentation/modules/B19.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 430](../functional_block_unresolved_device/example/example_0430/README.md) | H4 |

**Review required.** Confirm functional roles, device identity and assembly options from the source.

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_2_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 2 placements, 0 missing models and 0 placements to review. 18 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_2_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_adapter_2_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP32. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 114 terminals · partial

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
