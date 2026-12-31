# AirSeneor

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wangyeee_open_hardware_air_seneor_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_wangyeee_open_hardware_air_seneor_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **27 of 40 eligible references (67.5%)**. Those matches cover 13 distinct catalogue entries. The matcher excluded 31 other references. The PCB contains 43 footprints. Assembly placement coverage is unavailable. The match total includes 1 mounting hole. The component BOM excludes them.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C6 | 2 | [`electronic_capacitor_0603_4_7_micro_farad`](https://oom.lt/electronic_capacitor_0603_4_7_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2 | 1 | [`electronic_capacitor_0603_10_nano_farad`](https://oom.lt/electronic_capacitor_0603_10_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C3 | 1 | [`electronic_capacitor_0603_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0603_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C5, C7, C8, C9, C10, C11, C12, C13, C14 | 10 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D4 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D5 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| J3 | 1 | [`electronic_connector_header_2_54_mm_pitch_through_hole_4_pin`](https://oom.lt/electronic_connector_header_2_54_mm_pitch_through_hole_4_pin) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_120_ohm`](https://oom.lt/electronic_resistor_0603_120_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6, R7 | 2 | [`electronic_resistor_0603_22_ohm`](https://oom.lt/electronic_resistor_0603_22_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_680_ohm`](https://oom.lt/electronic_resistor_0603_680_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| REF** | 1 | [`mechanical_mounting_hole_3_2_mm_round_unplated`](https://oom.lt/mechanical_mounting_hole_3_2_mm_round_unplated) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | 1A | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| D2 | PESDCAN | Package_TO_SOT_SMD:SOT-23 | Component family was inferred, but package size was not. |
| D3 | 1A | Diode_SMD:D_SOD-123 | Component family was inferred, but package size was not. |
| J1 | EXT_ADC | Connector_PinHeader_2.00mm:PinHeader_1x06_P2.00mm_Vertical | Component family was inferred, but package size was not. |
| J2 | Conn_SWD | Connector_PinHeader_1.27mm:PinHeader_2x05_P1.27mm_Vertical_SMD | Component family was inferred, but package size was not. |
| J4 | M04x2 | Connector_PinHeader_2.54mm:PinHeader_2x04_P2.54mm_Horizontal | Component family was inferred, but package size was not. |
| U1 | SPX3819M5-L-3-3 | Package_TO_SOT_SMD:SOT-23-5 | No supported OOMP component family could be inferred. |
| U2 | MS5611 | Package_LGA:LGA-8_3x5mm_P1.25mm | No supported OOMP component family could be inferred. |
| U3 | LMV324 | Package_SO:SOIC-14_3.9x8.7mm_P1.27mm | No supported OOMP component family could be inferred. |
| U4 | MS4525DO | MEMS:MS4525DO-DS | No supported OOMP component family could be inferred. |
| U5 | TJA1050 | Package_SO:SOIC-8_3.9x4.9mm_P1.27mm | No supported OOMP component family could be inferred. |
| U6 | STM32F072CBTx | Package_QFP:LQFP-48_7x7mm_P0.5mm | No supported OOMP component family could be inferred. |
| Y1 | 8MHz | MurataResonators:CERALOCK-CSTCE | Component family was inferred, but package size was not. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original KICAD files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/wangyeee/OpenHardware)


<!-- square:start -->
## Inside the board

[board_pattern_sensor_environmental_atmospheric_pressure](../board_pattern_sensor_environmental_atmospheric_pressure/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [STM32F072 controller](oomp_normalized/presentation/modules/B1.svg) | [functional_block_controller_stm32](../functional_block_controller_stm32/README.md) | U6, R3, R4, Y1, C7, C8, C9, C10, C11, C12, C13, R8, R9, D4, D5 |
| [MS5611 barometer](oomp_normalized/presentation/modules/B2.svg) | [functional_block_sensor_pressure](../functional_block_sensor_pressure/README.md) | U2, C4 |
| [MS4525DO pressure channel](oomp_normalized/presentation/modules/B3.svg) | [functional_block_sensor_pressure](../functional_block_sensor_pressure/README.md) | U4, C5, R1, R2 |
| [LMV324 analogue inputs](oomp_normalized/presentation/modules/B4.svg) | [functional_block_analog_amplifier](../functional_block_analog_amplifier/README.md) | U3, J1, C6 |
| [TJA1050 CAN interface](oomp_normalized/presentation/modules/B5.svg) | [functional_block_communication_can](../functional_block_communication_can/README.md) | U5, J4, R5, D2, D3, C14 |
| [UART and supply](oomp_normalized/presentation/modules/B6.svg) | [functional_block_connector_uart_header](../functional_block_connector_uart_header/README.md) | J3, R6, R7, D1 |
| [SWD port](oomp_normalized/presentation/modules/B7.svg) | [functional_block_connector_debug](../functional_block_connector_debug/README.md) | J2 |
| [SPX3819 regulator](oomp_normalized/presentation/modules/B8.svg) | [functional_block_power_supply_regulator](../functional_block_power_supply_regulator/README.md) | U1, C1, C2, C3 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [Cortex debug](oomp_normalized/presentation/classifications/connector_standard_programming_cortex_debug.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [SPI](oomp_normalized/presentation/classifications/interface_digital_spi.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg) · [CAN](oomp_normalized/presentation/classifications/interface_industrial_can.svg) · [SWD](oomp_normalized/presentation/classifications/interface_programming_swd.svg)

**Legacy conversion notes**

- KiCad reported a board format conversion warning. Check the original zone fills before manufacture.
- Cache-based schematic translation. Review legacy project settings and text positioning.

[Source at 4e725d69d7](https://github.com/wangyeee/OpenHardware/tree/4e725d69d7705a40a0cc4b638c63e90efd8188ed) · [Source manifest](../../config/part_details/oomp_project_github_wangyeee_open_hardware_air_seneor_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 26 placements, 0 missing models and 0 placements to review. 13 footprints remain unmatched.

Original design from [wangyeee/OpenHardware](https://github.com/wangyeee/OpenHardware). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_wangyeee_open_hardware_air_seneor_current/original/upstream/1-README.md) · [2-LICENSE](../../config/part_details/oomp_project_github_wangyeee_open_hardware_air_seneor_current/original/upstream/2-LICENSE) · [3-README.md](../../config/part_details/oomp_project_github_wangyeee_open_hardware_air_seneor_current/original/upstream/3-README.md)
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

The air sensor uses a barometer and a second pressure channel alongside four analogue inputs, CAN and UART.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 179 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Verify the MS4525DO pressure range and port configuration. The sensor names alone do not establish calibration. KiCad reported a board format conversion warning. Check the original zone fills before manufacture. Cache-based schematic translation. Review legacy project settings and text positioning.
<!-- catalogue-blocks:end -->
