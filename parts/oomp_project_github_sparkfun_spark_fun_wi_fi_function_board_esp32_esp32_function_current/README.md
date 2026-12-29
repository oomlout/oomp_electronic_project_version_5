# Hardware/ESP32-Function

[OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5)

<!-- oomp:reference:start -->
## Board reference

[Printable A4](oomp_normalized/presentation/board_reference.pdf) · [All sheets](oomp_normalized/presentation/contact_sheet.pdf) · [Dimensions](oomp_normalized/presentation/images/dimensions_a4.pdf) · [Connector guide](oomp_normalized/presentation/images/pinout.pdf) · [Pin table](oomp_normalized/presentation/pinout.csv) · [Parts list](oomp_normalized/presentation/bom.csv) · [Survey](oomp_normalized/presentation/survey.png) · [AI notes](README_AI.md)

AI-assisted CAD reference. Check connector functions and orientation against the hardware.

| Board | Drawing | Connectors |
| :---: | :---: | :---: |
| [![Overview](oomp_normalized/presentation/previews/contact_sheet.webp)](oomp_normalized/presentation/contact_sheet.png) | [![Dimensions](oomp_normalized/presentation/previews/dimensions_a4.webp)](oomp_normalized/presentation/images/dimensions_a4.png) | [![Pinout](oomp_normalized/presentation/previews/pinout.webp)](oomp_normalized/presentation/images/pinout.png) |
<!-- oomp:reference:end -->


## Component matching

OOMP matched **18 of 25 eligible references (72.0%)**. Those matches cover 12 distinct catalogue entries. The matcher excluded 41 other references. The PCB contains 46 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C4, C6 | 2 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D1 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| Q2 | 1 | [`electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g`](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| R1, R2, R17, R18 | 4 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R3, R4 | 2 | [`electronic_resistor_0603_5100_ohm`](https://oom.lt/electronic_resistor_0603_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R5 | 1 | [`electronic_resistor_0603_22000_ohm`](https://oom.lt/electronic_resistor_0603_22000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R6 | 1 | [`electronic_resistor_0603_33000_ohm`](https://oom.lt/electronic_resistor_0603_33000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0603_1000_ohm`](https://oom.lt/electronic_resistor_0603_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| J1 | MICROMOD_FUNCTION_STANDARD | M.2-CARD-E-22_FUNCTION_STANDARD | No supported OOMP component family could be inferred. |
| J3 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| S1 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | EEPROM | SO08 | No supported OOMP component family could be inferred. |
| U2 | ESP-WROOM-3232D-NARROW | ESP-WROOM-32D-NARROW | No supported OOMP component family could be inferred. |
| U4 | CP210X | QFN24 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/SparkFun_WiFi_Function_Board_ESP32)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_spark_fun_wi_fi_function_board_esp32_esp32_function_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [mcu](../../navigation/board_pattern/mcu/README.md) / [esp32](../../navigation/board_pattern/mcu/esp32/README.md) / [example_0016](../board_pattern_mcu_esp32/example/example_0016/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="ESP32 Function modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0303/README.md) · [UART](../interface_digital_uart/example/example_0156/README.md) · [USB data](../interface_digital_usb/example/example_0109/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0134/README.md) · [USB receptacle](../component_role_connector_usb_receptacle/example/example_0088/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0226/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0261/README.md) · [Input bypass capacitor](../component_role_power_supply_input_bypass_capacitor/example/example_0177/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0183/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0236/README.md) |

[USB](#circuit-1) | [Boot](#circuit-2) | [Voltage sense](#circuit-3) | [Pullups · I²C](#circuit-4) | [Indicator](#circuit-5) | [Module](#circuit-6) | [Linear regulator](#circuit-7) | [Usb uart](#circuit-8) | [Enable bias](#circuit-9) | [Micromod](#circuit-10) | [USB](#circuit-11) | [Eeprom](#circuit-12) | [3.3V rail bypass](#circuit-13) | [Reset bias](#circuit-14) | [Test contacts](#circuit-15)

<a name="circuit-1"></a>
### USB · R3 · 5.1k

| Circuit and taxonomy | Components |
|---|---|
| [B1 · USB · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb](../../navigation/functional_block/communication/usb/README.md) / [cc_pulldown](../../navigation/functional_block/communication/usb/cc_pulldown/README.md) / [example_0023](../functional_block_communication_usb_cc_pulldown/example/example_0023/README.md) | [R3 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) · [R4 5.1k](https://oom.lt/electronic_resistor_0603_5100_ohm) |

<a name="circuit-2"></a>
### Boot · Q2 · MBT3904DW1T1

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Boot · Q2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [boot](../../navigation/functional_block/programming/boot/README.md) / [example_0023](../functional_block_programming_boot/example/example_0023/README.md) | [Q2 MBT3904DW1T1](https://oom.lt/electronic_transistor_sot_363_6_bipolar_npn_dual_general_purpose_40_volt_200_milliamp_onsemi_mbt3904dw1t1g) · [R17 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R18 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · [R2 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) · S1 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) · S2 MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL (unmatched) |

<a name="circuit-3"></a>
### Voltage sense · R5 · 22k

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Voltage sense · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [voltage_sense](../../navigation/functional_block/power_supply/voltage_sense/README.md) / [example_0008](../functional_block_power_supply_voltage_sense/example/example_0008/README.md) | [R5 22k](https://oom.lt/electronic_resistor_0603_22000_ohm) · [R6 33k](https://oom.lt/electronic_resistor_0603_33000_ohm) |

<a name="circuit-4"></a>
### Pullups · I²C · R8 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Pullups · I²C · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0175](../functional_block_communication_i2c_pullups/example/example_0175/README.md) | [R8 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R9 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP2 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-5"></a>
### Indicator · D1 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Indicator · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0355](../functional_block_indicator_status_power/example/example_0355/README.md) | [D1 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0603_1000_ohm) · JP1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-6"></a>
### Module · U2 · ESP-WROOM-3232D-NARROW

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Module · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [controller](../../navigation/functional_block/controller/README.md) / [module](../../navigation/functional_block/controller/module/README.md) / [esp32](../../navigation/functional_block/controller/module/esp32/README.md) / [example_0002](../functional_block_controller_module_esp32/example/example_0002/README.md) | U2 ESP-WROOM-3232D-NARROW (unmatched) |

<a name="circuit-7"></a>
### Linear regulator · U3 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B7 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0117](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0117/README.md)<br>↳ Input bypass · C6 1.0uF · VCC to GND<br>↳ Output bypass · C4 1.0uF · 3.3V to GND | [U3 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-8"></a>
### Usb uart · U4 · CP210X

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B8 · Usb uart · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [cp2102](../../navigation/functional_block/communication/usb_uart/cp2102/README.md) / [example_0010](../functional_block_communication_usb_uart_cp2102/example/example_0010/README.md) | U4 CP210X (unmatched) |

<a name="circuit-9"></a>
### Enable bias · R12 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B9 · Enable bias · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [enable_bias](../../navigation/functional_block/configuration/enable_bias/README.md) / [example_0008](../functional_block_configuration_enable_bias/example/example_0008/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-10"></a>
### Micromod · J1 · MICROMOD_FUNCTION_STANDARD

| Circuit and taxonomy | Components |
|---|---|
| [B10 · Micromod · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0005](../functional_block_connector_micromod/example/example_0005/README.md) | J1 MICROMOD_FUNCTION_STANDARD (unmatched) |

<a name="circuit-11"></a>
### USB · J3 · USB_C_2-LAYER_PADS

| Circuit and taxonomy | Components |
|---|---|
| [B11 · USB · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0246](../functional_block_connector_usb/example/example_0246/README.md) | J3 USB_C_2-LAYER_PADS (unmatched) |

<a name="circuit-12"></a>
### Eeprom · U1 · EEPROM

| Circuit and taxonomy | Components |
|---|---|
| [B12 · Eeprom · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0008](../functional_block_memory_eeprom/example/example_0008/README.md) | U1 EEPROM (unmatched) |

<a name="circuit-13"></a>
### 3.3V rail bypass · C1 · 0.1uF

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B13 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C1 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-14"></a>
### Reset bias · R1 · 10k

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Reset bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0106](../functional_block_programming_reset_bias/example/example_0106/README.md) | [R1 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |

<a name="circuit-15"></a>
### Test contacts · TP2 · TEST-POINTTP_15TH_THRU

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Test contacts · TP2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=49ad4d&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0713](../functional_block_test_contact/example/example_0713/README.md) | TP2 TEST-POINTTP_15TH_THRU (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

J1 exposes 16/RX and 17/TX plus I2C and address lines to U1. The USB bridge uses the other UART. S1 takes GPIO0 low, S2 takes CHIP_PU low. USB VBUS is sensed separately from VCC.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

15 blocks · 181 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
