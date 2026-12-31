# GenericSensor_v1

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

| Front pin labels | Back pin labels |
| :---: | :---: |
| ![Front pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins.png) | ![Back pin labels](oomp_normalized/presentation/data/generated_data/src/board_pins_bottom.png) |

## Component matching

OOMP matched **14 of 25 eligible references (56.0%)**. Those matches cover 6 distinct catalogue entries. The matcher excluded 19 other references. The PCB contains 25 footprints. Assembly placement coverage is unavailable. The match total includes 2 mounting holes. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2 | 2 | [`electronic_capacitor_0805_10_pico_farad`](https://oom.lt/electronic_capacitor_0805_10_pico_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C6, C7, C9 | 5 | [`electronic_capacitor_0805_100_nano_farad`](https://oom.lt/electronic_capacitor_0805_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C10 | 2 | [`electronic_capacitor_0805_1_micro_farad`](https://oom.lt/electronic_capacitor_0805_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0805`](https://oom.lt/electronic_led_0805) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| H1, H2 | 2 | [`mechanical_mounting_hole_2_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_2_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R7 | 2 | [`electronic_resistor_0805_12000_ohm`](https://oom.lt/electronic_resistor_0805_12000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| AE1 | Antenna_Chip | RF_Antenna:Texas_SWRA416_868MHz_915MHz | No supported OOMP component family could be inferred. |
| BOOT | BOOT | Button_Switch_SMD:SW_SPST_TL3342 | No supported OOMP component family could be inferred. |
| BT1 | Battery_Cell | Battery:CR123_holder | No supported OOMP component family could be inferred. |
| FB1 | Ferrite_Bead_Small | Resistor_SMD:R_0805_2012Metric | The component value could not be normalized into an OOMP ID. |
| J1 | Conn_01x06_Male | Connector_PinSocket_2.54mm:PinSocket_1x06_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_01x09_Male | Connector_PinSocket_2.54mm:PinSocket_1x09_P2.54mm_Vertical | Component family was inferred, but package size was not. |
| J3 | Conn_01x04_Male | Connector_PinSocket_2.54mm:PinSocket_2x02_P2.54mm_Vertical | The board uses a pin socket. A pin header alone does not establish the correct mating part. |
| RESET | RESET | Button_Switch_SMD:SW_SPST_TL3342 | Component family was inferred, but package size was not. |
| U1 | STM32L041K6Tx | Package_QFP:LQFP-32_7x7mm_P0.8mm | No supported OOMP component family could be inferred. |
| U2 | RFM95W-868S2 | RF_Module:HOPERF_RFM9XW_SMD | No supported OOMP component family could be inferred. |
| Y1 | 32KHz | Crystal:Crystal_SMD_3215-2Pin_3.2x1.5mm | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/angelnu/LorawanSensor)


<!-- square:start -->
## Inside the board

[board_pattern_radio_lora](../board_pattern_radio_lora/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Indicator](oomp_normalized/presentation/modules/B1.svg) | [functional_block_indicator_activity](../functional_block_indicator_activity/README.md) | D1, R3 |
| [STM32L041K6Tx](oomp_normalized/presentation/modules/B2.svg) | [functional_block_controller_microcontroller_stm32l041k6tx](../functional_block_controller_microcontroller_stm32l041k6tx/README.md) | U1, C6, C9 |
| [Capacitors · VDDA](oomp_normalized/presentation/modules/B3.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C8, C7 |
| [Capacitor](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C1 |
| [Capacitor](oomp_normalized/presentation/modules/B5.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C2 |
| [Capacitor](oomp_normalized/presentation/modules/B6.svg) | [functional_block_analog_capacitor](../functional_block_analog_capacitor/README.md) | C4 |
| [Rail bias](oomp_normalized/presentation/modules/B7.svg) | [functional_block_analog_rail_bias](../functional_block_analog_rail_bias/README.md) | R7 |
| [Crystal](oomp_normalized/presentation/modules/B8.svg) | [functional_block_clock_crystal](../functional_block_clock_crystal/README.md) | Y1 |
| [Radio](oomp_normalized/presentation/modules/B9.svg) | [functional_block_communication_radio](../functional_block_communication_radio/README.md) | U2 |
| [Contact](oomp_normalized/presentation/modules/B10.svg) | [functional_block_connector_contact](../functional_block_connector_contact/README.md) | J2 |
| [Header](oomp_normalized/presentation/modules/B11.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J3 |
| [Header](oomp_normalized/presentation/modules/B12.svg) | [functional_block_connector_header](../functional_block_connector_header/README.md) | J1 |
| [Switch](oomp_normalized/presentation/modules/B13.svg) | [functional_block_input_switch](../functional_block_input_switch/README.md) | BOOT |
| [Bypass · +3V3](oomp_normalized/presentation/modules/B14.svg) | [functional_block_power_supply_bypass](../functional_block_power_supply_bypass/README.md) | C10, C5 |
| [Ferrite](oomp_normalized/presentation/modules/B15.svg) | [functional_block_power_supply_ferrite](../functional_block_power_supply_ferrite/README.md) | FB1 |
| [Reset](oomp_normalized/presentation/modules/B16.svg) | [functional_block_programming_reset](../functional_block_programming_reset/README.md) | RESET |
| [Device](oomp_normalized/presentation/modules/B17.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | AE1 |
| [Device](oomp_normalized/presentation/modules/B18.svg) | [functional_block_unresolved_device](../functional_block_unresolved_device/README.md) | BT1 |

[LED current-limiting resistor](oomp_normalized/presentation/classifications/component_role_indicator_current_limiting_resistor.svg) · [Indicator LED](oomp_normalized/presentation/classifications/component_role_indicator_led.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 333d283c6b](https://github.com/angelnu/LorawanSensor/tree/333d283c6be5dca27425b8ab5e4768c4795e1b8f) · [Source manifest](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 12 placements, 0 missing models and 0 placements to review. 11 footprints remain unmatched.

Original design from [angelnu/LorawanSensor](https://github.com/angelnu/LorawanSensor). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-LICENSE](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/original/upstream/1-LICENSE) · [2-README.md](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/original/upstream/2-README.md) · [3-README.md](../../config/part_details/oomp_project_github_angelnu_lorawan_sensor_generic_sensor_current/original/upstream/3-README.md)

KiCad symbol cache recovered from [commit a7b973c4d1](https://raw.githubusercontent.com/angelnu/LorawanSensor/a7b973c4d1eed1d15a42436d32d62e4f7930d047/devices/GenericSensor/KiCad/GenericSensor_v1-cache.lib). PCB, schematic and project files match byte for byte.
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

Proposed from the project description and CAD evidence including RFM95W. Preliminary roles from component identifiers, pad groups and placement.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

18 blocks · 102 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
