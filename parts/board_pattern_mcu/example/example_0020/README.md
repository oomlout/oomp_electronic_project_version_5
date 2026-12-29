<!-- pattern-examples:start -->
# DA16200 Thing Plus · example_0020

[board_pattern_mcu](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d1a3bf)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d1a3bf modules">](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md#inside-the-board)

Source · sparkfun · d1a3bf · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0170/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0310/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · Yellow | [B3](../../../functional_block_indicator_activity/example/example_0867/README.md), [B5](../../../functional_block_indicator_activity/example/example_0868/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0180/README.md) |
| [Module](../../../../navigation/functional_block/controller/module/da16200/README.md) | U1 · DA16200MOD | [B6](../../../functional_block_controller_module_da16200/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/xc6222/README.md) | U7 · XC6222B331MR-G<br>Output bypass C1 · Output bypass C9 | [B7](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0010/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 2 × 4.7uF + 1 more | [B8](../../../functional_block_analog_capacitor/example/example_1614/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1614/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1615/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0828/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0831/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1A/23V/620mV | [B13](../../../functional_block_analog_diode/example/example_0570/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10k · 2 × 4.7k + 2 more | [B14](../../../functional_block_analog_rail_bias/example/example_1891/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0938/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1892/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1893/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1894/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1895/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_1896/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1897/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 27 · 100 + 1 more | [B22](../../../functional_block_analog_resistor/example/example_1215/README.md), [B23](../../../functional_block_analog_resistor/example/example_1216/README.md), [B24](../../../functional_block_analog_resistor/example/example_1217/README.md), [B25](../../../functional_block_analog_resistor/example/example_1218/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 20V/4.2A/52mΩ/1.4W | [B26](../../../functional_block_analog_transistor/example/example_0310/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831 | [B27](../../../functional_block_battery_charger/example/example_0058/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340/README.md) | U2 · CH340E_MSOP10 | [B28](../../../functional_block_communication_usb_uart_ch340/example/example_0029/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 4 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-COMBO_2_NC_TRACE + 1 more | [B29](../../../functional_block_configuration_strap/example/example_0988/README.md), [B30](../../../functional_block_configuration_strap/example/example_0989/README.md), [B31](../../../functional_block_configuration_strap/example/example_0990/README.md), [B32](../../../functional_block_configuration_strap/example/example_0991/README.md), [B33](../../../functional_block_configuration_strap/example/example_0992/README.md), [B34](../../../functional_block_configuration_strap/example/example_0993/README.md) |
| [JTAG header](../../../../navigation/functional_block/connector/jtag/header/1_27_mm/dual_row/README.md) | J7 · 2 × 5 · 1.27 mm | [B35](../../../functional_block_connector_header/example/example_2705/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J2 · 28 pads | [B36](../../../functional_block_connector_header_thing_plus/example/example_0012/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J4 · 2 pads · 2 mm | [B37](../../../functional_block_connector_jst/example/example_0114/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | J5 · USB C | [B38](../../../functional_block_connector_usb/example/example_0357/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | MOMENTARY-SWITCH-SPST-SMD-5.2MM-TALL · SWITCH-SPDT-SMD-AYZ0202 | [B39](../../../functional_block_input_switch/example/example_0686/README.md), [B40](../../../functional_block_input_switch/example/example_0687/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R13 · 10k | [B41](../../../functional_block_programming_reset_bias/example/example_0161/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | D5 · PRTR5V0U2F | [B42](../../../functional_block_protection_transient_suppression/example/example_0102/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3 | [B43](../../../functional_block_test_contact/example/example_1074/README.md), [B44](../../../functional_block_test_contact/example/example_1075/README.md) |
<!-- pattern-examples:end -->
