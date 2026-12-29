# Hardware/SparkFun_MicroMod_DA16200_Function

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

OOMP matched **22 of 32 eligible references (68.8%)**. Those matches cover 11 distinct catalogue entries. The matcher excluded 65 other references. The PCB contains 57 footprints. Assembly placement coverage is unavailable.

### Matched parts

| Board references | Qty | OOMP catalogue ID | Match evidence | 3D placement |
| --- | ---: | --- | --- | --- |
| C1 | 1 | [`electronic_capacitor_0603_10_micro_farad`](https://oom.lt/electronic_capacitor_0603_10_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C2, C3, C4, C6 | 4 | [`electronic_capacitor_0603_1_micro_farad`](https://oom.lt/electronic_capacitor_0603_1_micro_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| C5, C8, C9 | 3 | [`electronic_capacitor_0603_100_nano_farad`](https://oom.lt/electronic_capacitor_0603_100_nano_farad) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| D3 | 1 | [`electronic_led_0603_red`](https://oom.lt/electronic_led_0603_red) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R2, R3, R4, R5, R6, R10 | 6 | [`electronic_resistor_0603_4700_ohm`](https://oom.lt/electronic_resistor_0603_4700_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R7 | 1 | [`electronic_resistor_0402_1000_ohm`](https://oom.lt/electronic_resistor_0402_1000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R8, R9 | 2 | [`electronic_resistor_0402_5100_ohm`](https://oom.lt/electronic_resistor_0402_5100_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R11 | 1 | [`electronic_resistor_0603_10000_ohm`](https://oom.lt/electronic_resistor_0603_10000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| R12 | 1 | [`electronic_resistor_0603_100000_ohm`](https://oom.lt/electronic_resistor_0603_100000_ohm) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |
| U2 | 1 | [`electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e`](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e) | Family, package and contact count agree. The catalogue order is representative only. | awaiting render |
| U3 | 1 | [`electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3`](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) | Exact OOMP ID resolved from the recorded component identity and package evidence. | awaiting render |

### Unmatched parts

| Reference | Source value | Footprint | Why the match failed |
| --- | --- | --- | --- |
| D1 | DIODE-SCHOTTKY-BAT60A | SOD-323 | Component family was inferred, but package size was not. |
| D2 | DIODE-SCHOTTKY-BAT60A | SOD-323 | Component family was inferred, but package size was not. |
| J1 | MICROMOD_FUNCTION_STANDARD | M.2-CARD-E-22_FUNCTION_STANDARD | No supported OOMP component family could be inferred. |
| J2 | CORTEX_JTAG_DEBUG | 2X5-PTH-1.27MM-NO_SILK | No supported OOMP component family could be inferred. |
| J3 | USB_C_2-LAYER_PADS | USB-C-16P-2LAYER-PADS | Component family was inferred, but package size was not. |
| R1 |   | 0603 | The component value could not be normalized into an OOMP ID. |
| S1 | WPS | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| S2 | FACTORY_RESET | TACTILE_SWITCH_SMD_5.2MM | No supported OOMP component family could be inferred. |
| U1 | DA16200MOD | XCVR_DA16200MOD-AAC4WA32 | No supported OOMP component family could be inferred. |
| U4 | EEPROM | SO08 | No supported OOMP component family could be inferred. |

[Per-reference match evidence](oomp_normalized/oomp/matches.json) · [Part counts](oomp_normalized/presentation/part_counts.json) · [Unmatched records](oomp_normalized/presentation/unmatched_parts.json)

## Conversion and fabrication

Fabrication outputs have not been generated.

[Original EAGLE files](oomp_normalized/original/) · [Converted KiCad files](oomp_normalized/original_converted/) · [Upstream repository](https://github.com/sparkfun/MicroMod_DA16200_Function)


<!-- square:start -->
## Inside the board

[Browse by function](../../docs/functional_blocks/README.md) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce) · [PCB and schematic](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/functional_blocks.html)

Board pattern · [board_pattern](../../navigation/board_pattern/README.md) / [radio](../../navigation/board_pattern/radio/README.md) / [wifi](../../navigation/board_pattern/radio/wifi/README.md) / [example_0001](../board_pattern_radio_wifi/example/example_0001/README.md)

[<img src="oomp_normalized/presentation/module_square.svg" width="640" alt="Spark Fun Micro Mod DA16200 Function modules">](oomp_normalized/presentation/module_square.svg)

| Browse | Evidence on this board |
|---|---|
| [Interface](../interface/README.md) | [I²C](../interface_digital_i2c/example/example_0130/README.md) · [SPI](../interface_digital_spi/example/example_0051/README.md) |
| [Component role](../component_role/README.md) | [I²C bus pull-up resistor](../component_role_communication_i2c_bus_pull_up_resistor/example/example_0052/README.md) · [LED current-limiting resistor](../component_role_indicator_current_limiting_resistor/example/example_0090/README.md) · [Indicator LED](../component_role_indicator_led/example/example_0108/README.md) · [Local bypass capacitor](../component_role_power_supply_local_bypass_capacitor/example/example_0109/README.md) · [Output bypass capacitor](../component_role_power_supply_output_bypass_capacitor/example/example_0075/README.md) · [Regulating element](../component_role_power_supply_regulating_element/example/example_0096/README.md) · [Reset bias resistor](../component_role_programming_reset_bias_resistor/example/example_0039/README.md) · [Reset switch](../component_role_programming_reset_switch/example/example_0036/README.md) |

Capacitors marked *inferred* share a rail and ground with a nearby IC. Placement suggests the pairing.

[Diode or](#circuit-1) | [Pullups · I²C](#circuit-2) | [Indicator](#circuit-3) | [Linear regulator](#circuit-4) | [Capacitor](#circuit-5) | [Rail bias](#circuit-6) | [Resistor](#circuit-7) | [Radio](#circuit-8) | [Usb uart](#circuit-9) | [Strap](#circuit-10) | [Micromod](#circuit-11) | [USB](#circuit-12) | [Switch](#circuit-13) | [Eeprom](#circuit-14) | [3.3V rail bypass](#circuit-15) | [Debug port](#circuit-16) | [Reset](#circuit-17) | [Reset bias](#circuit-18) | [Test contacts](#circuit-19)

<a name="circuit-1"></a>
### Diode or · D1 · DIODE-SCHOTTKY-BAT60A

| Circuit and taxonomy | Components |
|---|---|
| [B1 · Diode or · D1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B1)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [diode_or](../../navigation/functional_block/power_supply/diode_or/README.md) / [example_0027](../functional_block_power_supply_diode_or/example/example_0027/README.md) | D1 DIODE-SCHOTTKY-BAT60A (unmatched) · D2 DIODE-SCHOTTKY-BAT60A (unmatched) · [C6 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-2"></a>
### Pullups · I²C · R10 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B2 · Pullups · I²C · R10](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B2)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [i2c](../../navigation/functional_block/communication/i2c/README.md) / [pullups](../../navigation/functional_block/communication/i2c/pullups/README.md) / [example_0124](../functional_block_communication_i2c_pullups/example/example_0124/README.md) | [R10 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · [R6 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) · JP2 JUMPER-SMT_3_2-NC_TRACE_SILK (unmatched) |

<a name="circuit-3"></a>
### Indicator · D3 · RED

The indicator makes the state of a supply or signal visible.

| Circuit and taxonomy | Components |
|---|---|
| [B3 · Indicator · D3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B3)<br>[functional_block](../../navigation/functional_block/README.md) / [indicator](../../navigation/functional_block/indicator/README.md) / [status](../../navigation/functional_block/indicator/status/README.md) / [power](../../navigation/functional_block/indicator/status/power/README.md) / [example_0179](../functional_block_indicator_status_power/example/example_0179/README.md) | [D3 RED](https://oom.lt/electronic_led_0603_red) · [R7 1k](https://oom.lt/electronic_resistor_0402_1000_ohm) · JP1 JUMPER-SMT_2_NC_TRACE_SILK (unmatched) |

<a name="circuit-4"></a>
### Linear regulator · U3 · 3.3V

A linear regulator reduces an input voltage to a regulated output.

| Circuit and taxonomy | Components |
|---|---|
| [B4 · Linear regulator · U3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B4)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [linear_regulator](../../navigation/functional_block/power_supply/linear_regulator/README.md) / [ap2112k](../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) / [example_0083](../functional_block_power_supply_linear_regulator_ap2112k/example/example_0083/README.md)<br>↳ Output bypass · C4 1.0uF · 3.3V to GND<br>↳ Output bypass · C5 0.1uF · 3.3V to GND | [U3 3.3V](https://oom.lt/electronic_ic_power_management_linear_voltage_regulator_sot_23_5_diodes_ap2112k_3_3) · [C5 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) · [C4 1.0uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-5"></a>
### Capacitor · C7 · DNP

| Circuit and taxonomy | Components |
|---|---|
| [B5 · Capacitor · C7](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B5)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [capacitor](../../navigation/functional_block/analog/capacitor/README.md) / [example_0855](../functional_block_analog_capacitor/example/example_0855/README.md) | C7 DNP (unmatched) |

<a name="circuit-6"></a>
### Rail bias · 3 × 4.7k · 2 × 5.1k + 2 more

| Circuit and taxonomy | Components |
|---|---|
| [B6 · Rail bias · R1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B6)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0972](../functional_block_analog_rail_bias/example/example_0972/README.md) | R1   (unmatched) |
| [B7 · Rail bias · R11](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B7)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0976](../functional_block_analog_rail_bias/example/example_0976/README.md) | [R11 10k](https://oom.lt/electronic_resistor_0603_10000_ohm) |
| [B8 · Rail bias · R2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B8)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0977](../functional_block_analog_rail_bias/example/example_0977/README.md) | [R2 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B9 · Rail bias · R3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B9)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0978](../functional_block_analog_rail_bias/example/example_0978/README.md) | [R3 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B10 · Rail bias · R4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B10)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0973](../functional_block_analog_rail_bias/example/example_0973/README.md) | [R4 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |
| [B11 · Rail bias · R8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B11)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0974](../functional_block_analog_rail_bias/example/example_0974/README.md) | [R8 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |
| [B12 · Rail bias · R9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B12)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [rail_bias](../../navigation/functional_block/analog/rail_bias/README.md) / [example_0975](../functional_block_analog_rail_bias/example/example_0975/README.md) | [R9 5.1k](https://oom.lt/electronic_resistor_0402_5100_ohm) |

<a name="circuit-7"></a>
### Resistor · R12 · 100k

| Circuit and taxonomy | Components |
|---|---|
| [B13 · Resistor · R12](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B13)<br>[functional_block](../../navigation/functional_block/README.md) / [analog](../../navigation/functional_block/analog/README.md) / [resistor](../../navigation/functional_block/analog/resistor/README.md) / [example_0581](../functional_block_analog_resistor/example/example_0581/README.md) | [R12 100k](https://oom.lt/electronic_resistor_0603_100000_ohm) |

<a name="circuit-8"></a>
### Radio · U1 · DA16200MOD

| Circuit and taxonomy | Components |
|---|---|
| [B14 · Radio · U1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B14)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [radio](../../navigation/functional_block/communication/radio/README.md) / [da16200](../../navigation/functional_block/communication/radio/da16200/README.md) / [example_0001](../functional_block_communication_radio_da16200/example/example_0001/README.md) | U1 DA16200MOD (unmatched) |

<a name="circuit-9"></a>
### Usb uart · U2 · CH340E_MSOP10

A USB-to-UART bridge connects a computer to a serial data interface.

| Circuit and taxonomy | Components |
|---|---|
| [B15 · Usb uart · U2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B15)<br>[functional_block](../../navigation/functional_block/README.md) / [communication](../../navigation/functional_block/communication/README.md) / [usb_uart](../../navigation/functional_block/communication/usb_uart/README.md) / [ch340](../../navigation/functional_block/communication/usb_uart/ch340/README.md) / [example_0009](../functional_block_communication_usb_uart_ch340/example/example_0009/README.md)<br>↳ Local bypass · C8 0.1uF · 3.3V to GND (inferred, 3.23 mm) | [U2 CH340E_MSOP10](https://oom.lt/electronic_ic_converter_usb_to_serial_converter_msop_10_wch_ch340e) |
| [B21 · Local bypass for U2 (inferred) · C8](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B21)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C8 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |

<a name="circuit-10"></a>
### Strap · JP3 · JUMPER-SMT_2_NO_SILK

| Circuit and taxonomy | Components |
|---|---|
| [B16 · Strap · JP3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B16)<br>[functional_block](../../navigation/functional_block/README.md) / [configuration](../../navigation/functional_block/configuration/README.md) / [strap](../../navigation/functional_block/configuration/strap/README.md) / [example_0530](../functional_block_configuration_strap/example/example_0530/README.md) | JP3 JUMPER-SMT_2_NO_SILK (unmatched) |

<a name="circuit-11"></a>
### Micromod · J1 · MICROMOD_FUNCTION_STANDARD

| Circuit and taxonomy | Components |
|---|---|
| [B17 · Micromod · J1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B17)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [micromod](../../navigation/functional_block/connector/micromod/README.md) / [example_0003](../functional_block_connector_micromod/example/example_0003/README.md) | J1 MICROMOD_FUNCTION_STANDARD (unmatched) |

<a name="circuit-12"></a>
### USB · J3 · USB_C_2-LAYER_PADS

| Circuit and taxonomy | Components |
|---|---|
| [B18 · USB · J3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B18)<br>[functional_block](../../navigation/functional_block/README.md) / [connector](../../navigation/functional_block/connector/README.md) / [usb](../../navigation/functional_block/connector/usb/README.md) / [example_0204](../functional_block_connector_usb/example/example_0204/README.md) | J3 USB_C_2-LAYER_PADS (unmatched) |

<a name="circuit-13"></a>
### Switch · S1 · WPS

| Circuit and taxonomy | Components |
|---|---|
| [B19 · Switch · S1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B19)<br>[functional_block](../../navigation/functional_block/README.md) / [input](../../navigation/functional_block/input/README.md) / [switch](../../navigation/functional_block/input/switch/README.md) / [example_0468](../functional_block_input_switch/example/example_0468/README.md) | S1 WPS (unmatched) |

<a name="circuit-14"></a>
### Eeprom · U4 · EEPROM

| Circuit and taxonomy | Components |
|---|---|
| [B20 · Eeprom · U4](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B20)<br>[functional_block](../../navigation/functional_block/README.md) / [memory](../../navigation/functional_block/memory/README.md) / [eeprom](../../navigation/functional_block/memory/eeprom/README.md) / [example_0006](../functional_block_memory_eeprom/example/example_0006/README.md) | U4 EEPROM (unmatched) |

<a name="circuit-15"></a>
### 3.3V rail bypass · 2 × 1uF · 0.1uF + 1 more

A bypass capacitor sits between a rail and its return.

| Circuit and taxonomy | Components |
|---|---|
| [B22 · 3.3V rail bypass · C9](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B22)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1051](../functional_block_power_supply_bypass/example/example_1051/README.md) | [C9 0.1uF](https://oom.lt/electronic_capacitor_0603_100_nano_farad) |
| [B23 · 3.3V rail bypass · C1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B23)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_1020](../functional_block_power_supply_bypass/example/example_1020/README.md) | [C1 10uF](https://oom.lt/electronic_capacitor_0603_10_micro_farad) |
| [B24 · 3.3V rail bypass · C2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B24)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0988](../functional_block_power_supply_bypass/example/example_0988/README.md) | [C2 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |
| [B25 · 3.3V rail bypass · C3](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B25)<br>[functional_block](../../navigation/functional_block/README.md) / [power_supply](../../navigation/functional_block/power_supply/README.md) / [bypass](../../navigation/functional_block/power_supply/bypass/README.md) / [example_0988](../functional_block_power_supply_bypass/example/example_0988/README.md) | [C3 1uF](https://oom.lt/electronic_capacitor_0603_1_micro_farad) |

<a name="circuit-16"></a>
### Debug port · J2 · CORTEX_JTAG_DEBUG

| Circuit and taxonomy | Components |
|---|---|
| [B26 · Debug port · J2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B26)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [debug_port](../../navigation/functional_block/programming/debug_port/README.md) / [example_0021](../functional_block_programming_debug_port/example/example_0021/README.md) | J2 CORTEX_JTAG_DEBUG (unmatched) |

<a name="circuit-17"></a>
### Reset · S2 · FACTORY_RESET

| Circuit and taxonomy | Components |
|---|---|
| [B27 · Reset · S2](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B27)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset](../../navigation/functional_block/programming/reset/README.md) / [example_0116](../functional_block_programming_reset/example/example_0116/README.md) | S2 FACTORY_RESET (unmatched) |

<a name="circuit-18"></a>
### Reset bias · R5 · 4.7k

| Circuit and taxonomy | Components |
|---|---|
| [B28 · Reset bias · R5](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B28)<br>[functional_block](../../navigation/functional_block/README.md) / [programming](../../navigation/functional_block/programming/README.md) / [reset_bias](../../navigation/functional_block/programming/reset_bias/README.md) / [example_0090](../functional_block_programming_reset_bias/example/example_0090/README.md) | [R5 4.7k](https://oom.lt/electronic_resistor_0603_4700_ohm) |

<a name="circuit-19"></a>
### Test contacts · TP1 · TEST-POINT3

| Circuit and taxonomy | Components |
|---|---|
| [B29 · Test contacts · TP1](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c50ce&block=B29)<br>[functional_block](../../navigation/functional_block/README.md) / [test](../../navigation/functional_block/test/README.md) / [contact](../../navigation/functional_block/test/contact/README.md) / [example_0593](../functional_block_test_contact/example/example_0593/README.md) | TP1 TEST-POINT3 (unmatched) |
<!-- square:end -->

<!-- catalogue-blocks:start -->
## Functional blocks

U2 TXO feeds U1 UART_RXD and RXI returns UART_TXD. J1 exposes U1RXI and U1TXO separately. U4 uses the shared I2C lines. R1 value is unspecified.

[![Functional overview](oomp_normalized/presentation/functional_blocks.png)](oomp_normalized/presentation/functional_blocks.pdf)

29 blocks · 189 terminals · proposed

[Open locally](oomp_normalized/presentation/functional_blocks.html) · [PDF](oomp_normalized/presentation/functional_blocks.pdf) · [Analysis](oomp_normalized/analysis/functional_blocks.yaml)

Confirm functional roles, device identity and assembly options from the source.
<!-- catalogue-blocks:end -->
