# RPi-UNO-HAT_v10

[Board explorer on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_uno_hat_rpi_uno_hat_current/oomp_normalized/presentation/board_explorer.html) · [Interactive BOM on GitHub](https://github.com/oomlout/oomp_electronic_project_version_5/blob/main/parts/oomp_project_github_watterott_rpi_uno_hat_rpi_uno_hat_current/oomp_normalized/presentation/ibom.html) · [Schematic](oomp_normalized/presentation/data/generated_data/src/schematic.svg) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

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

OOMP matched **30 of 47 eligible references (63.8%)**. Those matches cover 8 distinct catalogue entries. The matcher excluded 64 other references. The PCB contains 61 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1, C2, C3, C4, C5, C6, C7, C10, C11 | 9 | [`electronic_capacitor_0402_100_nano_farad`](https://oom.lt/electronic_capacitor_0402_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C8, C9 | 2 | [`electronic_capacitor_0402_2_2_micro_farad`](https://oom.lt/electronic_capacitor_0402_2_2_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D13 | 1 | [`electronic_led_0603_blue`](https://oom.lt/electronic_led_0603_blue) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| POWER0 | 1 | [`electronic_led_0603_green`](https://oom.lt/electronic_led_0603_green) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R1, R2, R3 | 3 | [`electronic_resistor_0402_3900_ohm`](https://oom.lt/electronic_resistor_0402_3900_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R4 | 1 | [`electronic_resistor_0402_10000_ohm`](https://oom.lt/electronic_resistor_0402_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5, R6, R7, R8, R9, R10, R11, R12, R13, R14, R15 | 11 | [`electronic_resistor_0402_4700_ohm`](https://oom.lt/electronic_resistor_0402_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R16, R17 | 2 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| ARD1 | A-UNO_ISP-BRD-WITHOUT-HOLES | A-UNO-ISP_CON-WITHOUT-HOLES | No supported OOMP component family could be inferred. |
| D1 | DIODE-SOD80 | SOD80 | Component family was inferred, but package size was not. |
| DC/DC0 | MA03-1 | MA03-1 | Component family was inferred, but package size was not. |
| FTDI0 | FTDI | FTDI | No supported OOMP component family could be inferred. |
| I2C-EXT.0 | JST_PH_4B4B-PH-SM4-TB | JST_B4B-PH-SM4-TB | No supported OOMP component family could be inferred. |
| IC1 | 24LC-I/OT | SOT23-5 | No supported OOMP component family could be inferred. |
| IC2 | ATMEGA328-AU | TQFP32 | No supported OOMP component family could be inferred. |
| IC3 | LDO-TS9011-3V3 | SOT23 | No supported OOMP component family could be inferred. |
| J1 | DC-JACK | DC-JACK | No supported OOMP component family could be inferred. |
| J2 | DC-JACK | DC-JACK | No supported OOMP component family could be inferred. |
| L1 | INDUCTOR-0603 | C0603 | No supported OOMP component family could be inferred. |
| Q1 | 16MHz | CRYSTAL_32X13 | Component family was inferred, but package size was not. |
| RPI0 | RPI_B+-HAT | RPI-B+HAT | PCB pad count or mounting type conflicts with the inferred part. |
| RST0 | SW-TACTILE-PTS840P | SW_PTS840P | PCB pad count or mounting type conflicts with the inferred part. |
| T1 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T2 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |
| T3 | BSS138PS | SOT363 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Conversion validation **passed**. The netlist check reports that component values/UUIDs and named-net pin memberships match exactly. [Conversion validation](oomp_normalized/oomp/validation.json)

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [OOMP CAD](oomp_normalized/oomp/) · [Upstream repository](https://github.com/watterott/RPi-UNO-HAT)


<!-- square:start -->
## Inside the board

[board_pattern_interface_bus_adapter](../board_pattern_interface_bus_adapter/README.md)

[![Board modules](oomp_normalized/presentation/module_square.svg)](oomp_normalized/presentation/module_square.svg)

[Pattern comparison](oomp_normalized/presentation/pattern.svg) · [Linked KiCad project](oomp_normalized/oomp/working.kicad_pro) · [Model checks](oomp_normalized/oomp/model_references.json)

| Function | Circuit | References |
|---|---|---|
| [Pi host](oomp_normalized/presentation/modules/B1.svg) | [functional_block_connector_raspberry_pi](../functional_block_connector_raspberry_pi/README.md) | RPI0, TX0, RX0, RES0, SCL0, SDA0 |
| [HAT identification](oomp_normalized/presentation/modules/B2.svg) | [functional_block_memory_eeprom](../functional_block_memory_eeprom/README.md) | IC1, WP0, R1, R2, R3, C2 |
| [ATmega328](oomp_normalized/presentation/modules/B3.svg) | [functional_block_controller_microcontroller](../functional_block_controller_microcontroller/README.md) | IC2, Q1, C5, C6, C7, R4, L1, RST0 |
| [UNO shield and I²C](oomp_normalized/presentation/modules/B4.svg) | [functional_block_connector_arduino_shield](../functional_block_connector_arduino_shield/README.md) | ARD1, A6-SDA0, A7-SCL0, I2C-EXT.0, C3, C4 |
| [I²C and UART translation](oomp_normalized/presentation/modules/B5.svg) | [functional_block_interface_level_translation](../functional_block_interface_level_translation/README.md) | T1, T2, R5, R6, R7, R8, R9, R10, R11, R12 |
| [FTDI and reset](oomp_normalized/presentation/modules/B6.svg) | [functional_block_programming_debug_port](../functional_block_programming_debug_port/README.md) | FTDI0, VCC0, C10, C11, T3, R13, R14, R15, D13, R17 |
| [TS9011 regulator](oomp_normalized/presentation/modules/B7.svg) | [functional_block_power_supply_linear_regulator_3_3_volt](../functional_block_power_supply_linear_regulator_3_3_volt/README.md) | IC3, C8, C9, C1 |
| [Power connections](oomp_normalized/presentation/modules/B8.svg) | [functional_block_connector_power](../functional_block_connector_power/README.md) | J1, J2, D1, DC/DC0, POWER0, R16 |

[I²C bus pull-up resistor](oomp_normalized/presentation/classifications/component_role_communication_i2c_bus_pull_up_resistor.svg) · [Local bypass capacitor](oomp_normalized/presentation/classifications/component_role_power_supply_local_bypass_capacitor.svg) · [Regulating element](oomp_normalized/presentation/classifications/component_role_power_supply_regulating_element.svg) · [Reset bias resistor](oomp_normalized/presentation/classifications/component_role_programming_reset_bias_resistor.svg) · [Reset switch](oomp_normalized/presentation/classifications/component_role_programming_reset_switch.svg) · [Raspberry Pi 40-pin](oomp_normalized/presentation/classifications/connector_standard_expansion_raspberry_pi_40_pin.svg) · [I²C](oomp_normalized/presentation/classifications/interface_digital_i2c.svg) · [UART](oomp_normalized/presentation/classifications/interface_digital_uart.svg)

[Source at 799036381c](https://github.com/watterott/RPi-UNO-HAT/tree/799036381c560f4f66787d92a741a02741d2d863) · [Source manifest](../../config/part_details/oomp_project_github_watterott_rpi_uno_hat_rpi_uno_hat_current/original/source_manifest.yaml) · [CAD validation](oomp_normalized/oomp/validation.json)

Model registration found 30 placements, 0 missing models and 0 placements to review. 17 footprints remain unmatched.

Original design from [watterott/RPi-UNO-HAT](https://github.com/watterott/RPi-UNO-HAT). OOMP adds normalized KiCad files, component links, diagrams and analysis. The pinned originals and upstream notices are preserved.

[1-README.md](../../config/part_details/oomp_project_github_watterott_rpi_uno_hat_rpi_uno_hat_current/original/upstream/1-README.md)

Watterott electronic · Design and adaptation under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

A Raspberry Pi HAT links a local ATmega328 and UNO shield pins through translated serial and I²C signals.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

8 blocks · 243 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Check the serial and reset links, HAT identification data and external DC converter installation.
<!-- catalogue-blocks:end -->
