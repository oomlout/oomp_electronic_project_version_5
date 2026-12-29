<!-- pattern-examples:start -->
# Spark Fun Digi XBee Development Board · example_0011

[board_pattern_adapter_carrier](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=938029)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="938029 modules">](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/README.md#inside-the-board)

Source · sparkfun · 938029 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_development_board_spark_fun_digi_xbee_development_board_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | 2 × USB Female Type C Connector | [B1](../../../functional_block_connector_usb/example/example_0300/README.md), [B3](../../../functional_block_connector_usb/example/example_0301/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U4 · MCP73831 | [B2](../../../functional_block_battery_charger/example/example_0048/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_qwiic/example/example_0113/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R14 · 2.2k | [B5](../../../functional_block_communication_i2c_pullups/example/example_0230/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × Yellow · BLUE + 1 more | [B6](../../../functional_block_indicator_activity/example/example_0715/README.md), [B7](../../../functional_block_indicator_activity/example/example_0717/README.md), [B9](../../../functional_block_indicator_activity/example/example_0718/README.md), [B10](../../../functional_block_indicator_activity/example/example_0716/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B8](../../../functional_block_indicator_status_power/example/example_0283/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF · 10nF + 2 more | [B11](../../../functional_block_analog_capacitor/example/example_1391/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1392/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1409/README.md), [B14](../../../functional_block_analog_capacitor/example/example_1268/README.md), [B15](../../../functional_block_analog_capacitor/example/example_1393/README.md), [B16](../../../functional_block_analog_capacitor/example/example_0813/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/10V/280mV · 3A/40V/500mV | [B17](../../../functional_block_analog_diode/example/example_0495/README.md), [B18](../../../functional_block_analog_diode/example/example_0425/README.md), [B19](../../../functional_block_analog_diode/example/example_0496/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 0 · 100k + 1 more | [B20](../../../functional_block_analog_rail_bias/example/example_1602/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_1603/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_1053/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R3 · 10k | [B23](../../../functional_block_analog_resistor/example/example_0985/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q2 · 3.1A/30V/105mΩ | [B24](../../../functional_block_analog_transistor/example/example_0269/README.md) |
| [Usb switch](../../../../navigation/functional_block/communication/usb_switch/README.md) | U6 · FSUSB42MUX | [B25](../../../functional_block_communication_usb_switch/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231/README.md) | U7 · FT231XS | [B26](../../../functional_block_communication_usb_uart_ft231/example/example_0009/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK | [B27](../../../functional_block_configuration_strap/example/example_1046/README.md), [B28](../../../functional_block_configuration_strap/example/example_0827/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J8 · 2 pads · 2 mm | [B29](../../../functional_block_connector_battery/example/example_0043/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J10 · 1 pads | [B30](../../../functional_block_connector_header/example/example_2195/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J9 · 1 pads | [B31](../../../functional_block_connector_header/example/example_2198/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J12 · 2 pads · 2.54 mm | [B32](../../../functional_block_connector_header/example/example_2144/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 10 pads · 2.54 mm | [B33](../../../functional_block_connector_header/example/example_2196/README.md), [B34](../../../functional_block_connector_header/example/example_2197/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J2 · 20 pads | [B35](../../../functional_block_connector_header_xbee/example/example_0005/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL · SWITCH-DPDT-SMD-AYZ0202 | [B36](../../../functional_block_input_switch/example/example_0583/README.md), [B37](../../../functional_block_input_switch/example/example_0584/README.md), [B38](../../../functional_block_input_switch/example/example_0611/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 0.1uF · 2 × 22uF + 4 more | [B39](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1191/README.md), [B42](../../../functional_block_power_supply_bypass/example/example_1192/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1194/README.md), [B45](../../../functional_block_power_supply_bypass/example/example_1194/README.md), [B47](../../../functional_block_power_supply_bypass/example/example_1195/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 4.7uF | [B46](../../../functional_block_power_supply_bypass/example/example_1077/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 3.9UH | [B48](../../../functional_block_power_supply_inductor/example/example_0068/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/ap63203/README.md) | U2 · AP63203 | [B49](../../../functional_block_power_supply_switching_converter_ap63203/example/example_0004/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 2 × ESD Diode | [B50](../../../functional_block_protection_transient_suppression/example/example_0074/README.md), [B51](../../../functional_block_protection_transient_suppression/example/example_0075/README.md) |
<!-- pattern-examples:end -->
