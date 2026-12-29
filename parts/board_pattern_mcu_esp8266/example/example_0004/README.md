<!-- pattern-examples:start -->
# Spark Fun ESP8266 Thinga · example_0004

[board_pattern_mcu_esp8266](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b75af0)

[<img src="../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b75af0 modules">](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/README.md#inside-the-board)

Source · sparkfun · b75af0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_esp8266_thing_spark_fun_esp8266_thinga_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U2 · MCP73831 | [B1](../../../functional_block_battery_charger/example/example_0051/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 26MHz | [B2](../../../functional_block_clock_crystal/example/example_0167/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R11 · 2.2k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0282/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | GREEN · YELLOW | [B4](../../../functional_block_indicator_activity/example/example_0810/README.md), [B6](../../../functional_block_indicator_activity/example/example_0811/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D4 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0170/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/esp8266/README.md) | U1 · ESP8266<br>Local bypass C1 | [B7](../../../functional_block_controller_microcontroller_esp8266/example/example_0004/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U4 · AP2112K-3.3V<br>Input bypass C7 · Output bypass C9 | [B8](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0130/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/tmp1021/README.md) | U6 · DNP | [B9](../../../functional_block_sensor_environmental_tmp1021/example/example_0001/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tsl2561/README.md) | U7 · DNP<br>Local bypass C11 (inferred) | [B10](../../../functional_block_sensor_optical_tsl2561/example/example_0006/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1286/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1.0uF · 5.6pF | [B11](../../../functional_block_analog_capacitor/example/example_0825/README.md), [B12](../../../functional_block_analog_capacitor/example/example_0826/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | BAT20J · DIODEBAS16 | [B13](../../../functional_block_analog_diode/example/example_0526/README.md), [B14](../../../functional_block_analog_diode/example/example_0527/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K · 12k + 1 more | [B15](../../../functional_block_analog_rail_bias/example/example_0927/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0926/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1775/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1776/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_0929/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 0 · 200 + 1 more | [B20](../../../functional_block_analog_resistor/example/example_0549/README.md), [B21](../../../functional_block_analog_resistor/example/example_1089/README.md), [B22](../../../functional_block_analog_resistor/example/example_0551/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · 2.5A/30V | [B23](../../../functional_block_analog_transistor/example/example_0297/README.md) |
| [Antenna](../../../../navigation/functional_block/communication/antenna/README.md) | E1 · ANTENNATRACE | [B24](../../../functional_block_communication_antenna/example/example_0004/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER-PAD-2-NC_BY_TRACE · JUMPER-PAD-2-NOYES_SILK + 1 more | [B25](../../../functional_block_configuration_strap/example/example_0899/README.md), [B26](../../../functional_block_configuration_strap/example/example_0900/README.md), [B27](../../../functional_block_configuration_strap/example/example_0901/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B28](../../../functional_block_connector_battery/example/example_0071/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 10 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_2559/README.md), [B30](../../../functional_block_connector_header/example/example_2560/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP4 · 6 pads · 2.54 mm | [B31](../../../functional_block_connector_header_uart/example/example_0006/README.md) |
| [Rf](../../../../navigation/functional_block/connector/rf/README.md) | J1 · DNP | [B32](../../../functional_block_connector_rf/example/example_0014/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP1 · USB | [B33](../../../functional_block_connector_usb/example/example_0331/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S1 · SWITCH-SPDT-SMD-A | [B34](../../../functional_block_input_switch/example/example_0663/README.md) |
| [Flash](../../../../navigation/functional_block/memory/flash/README.md) | U3 · AT25SF041-SOIC8<br>Local bypass C10 (inferred) | [B35](../../../functional_block_memory_flash/example/example_0043/README.md), [B36](../../../functional_block_power_supply_bypass/example/example_0982/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · DNP | [B37](../../../functional_block_power_supply_bypass/example/example_0982/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1286/README.md) |
| [VBAT rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 4.7uF | [B38](../../../functional_block_power_supply_bypass/example/example_1017/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | 2 × DNP | [B41](../../../functional_block_power_supply_inductor/example/example_0040/README.md), [B42](../../../functional_block_power_supply_inductor/example/example_0041/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 10K | [B43](../../../functional_block_programming_reset_bias/example/example_0084/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/README.md) | U5 · DNP | [B44](../../../functional_block_security_authentication/example/example_0009/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 7 × TEST-POINT3X5 | [B45](../../../functional_block_test_contact/example/example_0554/README.md), [B46](../../../functional_block_test_contact/example/example_0555/README.md), [B47](../../../functional_block_test_contact/example/example_0556/README.md), [B48](../../../functional_block_test_contact/example/example_0557/README.md), [B49](../../../functional_block_test_contact/example/example_0558/README.md), [B50](../../../functional_block_test_contact/example/example_0559/README.md), [B51](../../../functional_block_test_contact/example/example_0736/README.md) |
<!-- pattern-examples:end -->
