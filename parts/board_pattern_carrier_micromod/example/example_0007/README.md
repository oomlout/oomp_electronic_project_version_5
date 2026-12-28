<!-- pattern-examples:start -->
# Spark Fun Main Board Single · example_0007

[board_pattern_carrier_micromod](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6fc0aa)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6fc0aa modules">](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md#inside-the-board)

Source · sparkfun · 6fc0aa · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | J3 · USB_C_2-LAYER_PADS | [B1](../../../functional_block_connector_usb/example/example_0214/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0033/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0045/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R14 · 2.2k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0137/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | 3 × RED | [B5](../../../functional_block_indicator_status_power/example/example_0188/README.md), [B6](../../../functional_block_indicator_status_power/example/example_0355/README.md), [B7](../../../functional_block_indicator_status_power/example/example_0189/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D4 · Yellow | [B8](../../../functional_block_indicator_activity/example/example_0444/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U4 · AP7347DQ-33W5-7K-3.3V<br>Input bypass C2 · Output bypass C1 | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0050/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U5 · AP7361C-33<br>Input bypass C5 · Input bypass C8 · Output bypass C11 · Output bypass C9 | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0081/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 10uF · 4.7uF | [B11](../../../functional_block_analog_capacitor/example/example_1189/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0813/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3.3V · 3A/40V/500mV | [B13](../../../functional_block_analog_diode/example/example_0372/README.md), [B14](../../../functional_block_analog_diode/example/example_0373/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 100k · 2 × 10k + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_1406/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1050/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1051/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1407/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1053/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1054/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1055/README.md) |
| [I2c bias](../../../../navigation/functional_block/communication/i2c_bias/README.md) | R4 · 100k | [B18](../../../functional_block_communication_i2c_bias/example/example_0009/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R18 · 100 | [B23](../../../functional_block_analog_resistor/example/example_0625/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 20V/4.2A/52mΩ/1.4W · 3.1A/30V/105mΩ | [B24](../../../functional_block_analog_transistor/example/example_0232/README.md), [B25](../../../functional_block_analog_transistor/example/example_0187/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-COMBO_2_NC_TRACE · 2 × JUMPER-SMT_2_NC_TRACE_SILK + 1 more | [B26](../../../functional_block_configuration_strap/example/example_0553/README.md), [B27](../../../functional_block_configuration_strap/example/example_0736/README.md), [B28](../../../functional_block_configuration_strap/example/example_0555/README.md), [B29](../../../functional_block_configuration_strap/example/example_1046/README.md), [B30](../../../functional_block_configuration_strap/example/example_0556/README.md), [B31](../../../functional_block_configuration_strap/example/example_0557/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J8 · 2 pads · 2 mm | [B32](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Electrical standoff](../../../../navigation/functional_block/connector/electrical_standoff/README.md) | 3 × STAND-OFF-REFLOW-M2.5_2.5MM_TALL | [B33](../../../functional_block_connector_electrical_standoff/example/example_0015/README.md), [B34](../../../functional_block_connector_electrical_standoff/example/example_0015/README.md), [B35](../../../functional_block_connector_electrical_standoff/example/example_0015/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J13 · 1 pads | [B36](../../../functional_block_connector_header/example/example_1479/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | J9 · 1 pads | [B37](../../../functional_block_connector_header/example/example_1966/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J12 · 2 pads · 2.54 mm | [B38](../../../functional_block_connector_header/example/example_2144/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J7 · 4 pads · 2.54 mm | [B39](../../../functional_block_connector_header/example/example_2065/README.md) |
| [SWD header](../../../../navigation/functional_block/connector/swd/header/1_27_mm/dual_row/README.md) | J5 · 2 × 5 · 1.27 mm | [B40](../../../functional_block_connector_header_swd/example/example_0016/README.md) |
| [Micromod](../../../../navigation/functional_block/connector/socket/micromod/README.md) | MICROMOD-2222-C · MICROMOD_FUNCTION_MAIN | [B41](../../../functional_block_connector_socket_micromod/example/example_0006/README.md), [B42](../../../functional_block_connector_socket_micromod/example/example_0007/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · BOOT | [B43](../../../functional_block_input_switch/example/example_0497/README.md) |
| [Multiplexer](../../../../navigation/functional_block/logic/multiplexer/README.md) | U1 · STG3856QTR | [B44](../../../functional_block_logic_multiplexer/example/example_0002/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J10 · MICRO-SD-PUSH-PUSH-EXT-PIN | [B45](../../../functional_block_memory_removable/example/example_0080/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 4.7uF | [B46](../../../functional_block_power_supply_bypass/example/example_1077/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B47](../../../functional_block_programming_reset/example/example_0122/README.md) |
| [Overcurrent](../../../../navigation/functional_block/protection/overcurrent/README.md) | F2 · 6V/2A | [B48](../../../functional_block_protection_overcurrent/example/example_0023/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | U3 · ESD Diode | [B49](../../../functional_block_protection_transient_suppression/example/example_0035/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3X5 | [B50](../../../functional_block_test_contact/example/example_0624/README.md), [B51](../../../functional_block_test_contact/example/example_0625/README.md), [B52](../../../functional_block_test_contact/example/example_0626/README.md), [B53](../../../functional_block_test_contact/example/example_0627/README.md) |
<!-- pattern-examples:end -->
