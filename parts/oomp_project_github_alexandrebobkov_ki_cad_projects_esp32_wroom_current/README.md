# esp32-wroom

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **6 of 21 eligible references (28.6%)**. Those matches cover 3 distinct catalogue entries. The matcher excluded 3 other references. The PCB contains 21 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| J1, J2 | 2 | [`electronic_connector_header_2_54_mm_pitch_through_hole_2_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_2_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_3_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_3_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J4, J5, J6 | 3 | [`electronic_connector_header_2_54_mm_pitch_through_hole_12_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_12_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| C1 | 100uF | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| C2 | 1uF | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| C3 | 10uF | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| C4 | 1nF | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| C5 | 1nF | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| D1 | LED | Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R1 | 470R | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R2 | 3K3 | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R3 | 5K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R4 | 470R | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| R5 | 5K | Resistor_THT:R_Axial_DIN0204_L3.6mm_D1.6mm_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| SW1 | Reset | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| SW2 | Flash | Button_Switch_THT:SW_PUSH_6mm | No supported OOMP component family could be inferred. |
| U1 | ESP32-WROOM-32 | Library:ESP32-WROOM-32D_Alex | No supported OOMP component family could be inferred. |
| U2 | LM7803_TO220 | Package_TO_SOT_THT:TO-220-3_Vertical | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/alexandrebobkov/KiCAD-Projects)


<!-- square:start -->
## Inside the board

[board_pattern_mcu_esp32](../board_pattern_mcu_esp32/README.md) / [Example 62](../board_pattern_mcu_esp32/example/example_0062/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) / [Example 1116](../functional_block_indicator_activity/example/example_1116/README.md) | D1, R5 |
| [ESP32-WROOM-32](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_esp32](../functional_block_controller_microcontroller_esp32/README.md) / [Example 104](../functional_block_controller_microcontroller_esp32/example/example_0104/README.md) | U1 |
| [Capacitor](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2125](../functional_block_analog_capacitor/example/example_2125/README.md) | C3 |
| [Capacitor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2126](../functional_block_analog_capacitor/example/example_2126/README.md) | C4 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) / [Example 2127](../functional_block_analog_capacitor/example/example_2127/README.md) | C5 |
| [Rail bias](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2622](../functional_block_analog_rail_bias/example/example_2622/README.md) | R2 |
| [Rail bias](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) / [Example 2623](../functional_block_analog_rail_bias/example/example_2623/README.md) | R3 |
| [Resistor](oomp_normalized/presentation/modules/B8.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) / [Example 1743](../functional_block_analog_resistor/example/example_1743/README.md) | R1 |
| [Resistor](oomp_normalized/presentation/modules/B9.svg) | [functional_block_analog_resistor](../functional_block_analog_resistor/README.md) / [Example 1744](../functional_block_analog_resistor/example/example_1744/README.md) | R4 |
| [Header](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3376](../functional_block_connector_header/example/example_3376/README.md) | J4 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3377](../functional_block_connector_header/example/example_3377/README.md) | J5 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3378](../functional_block_connector_header/example/example_3378/README.md) | J6 |
| [Header](oomp_normalized/presentation/modules/B13.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3379](../functional_block_connector_header/example/example_3379/README.md) | J1 |
| [Header](oomp_normalized/presentation/modules/B14.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3380](../functional_block_connector_header/example/example_3380/README.md) | J3 |
| [Header](oomp_normalized/presentation/modules/B15.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) / [Example 3381](../functional_block_connector_header/example/example_3381/README.md) | J2 |
| [Switch](oomp_normalized/presentation/modules/B16.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) / [Example 818](../functional_block_input_switch/example/example_0818/README.md) | SW2 |
| [Bypass · +3V3](oomp_normalized/presentation/modules/B17.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) / [Example 1544](../functional_block_power_supply_bypass/example/example_1544/README.md) | C1, C2 |
| [Reset](oomp_normalized/presentation/modules/B18.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) / [Example 239](../functional_block_programming_reset/example/example_0239/README.md) | SW1 |
| [LM7803_TO220](oomp_normalized/presentation/modules/B19.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) / [Example 466](../functional_block_unresolved_device/example/example_0466/README.md) | U2 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg)

[Source at 800bec0705](https://github.com/alexandrebobkov/KiCAD-Projects/tree/800bec0705f84f27a313743eeda735ef5c205496) · [Source manifest](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 6 placements, 0 missing models and 0 placements to review. 15 footprints remain unmatched.

Original design from [alexandrebobkov/KiCAD-Projects](https://github.com/alexandrebobkov/KiCAD-Projects). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_alexandrebobkov_ki_cad_projects_esp32_wroom_current/original/upstream/2-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including ESP32. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

19 blocks · 111 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
