<!-- pattern-examples:start -->
# Spark Fun Digi XBee Arduino Shield Qwiic · example_0006

[board_pattern_radio_xbee](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1ac96f)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1ac96f modules">](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/README.md#inside-the-board)

Source · sparkfun · 1ac96f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_digi_xbee_arduino_shield_usb_c_spark_fun_digi_xbee_arduino_shield_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB configuration](../../../../navigation/functional_block/connector/usb/README.md) | UART0 · USB Female Type C Connector | [B1](../../../functional_block_connector_usb/example/example_0203/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J4 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0113/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN + 1 more | [B3](../../../functional_block_indicator_activity/example/example_0407/README.md), [B4](../../../functional_block_indicator_activity/example/example_0408/README.md), [B6](../../../functional_block_indicator_activity/example/example_0409/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · RED | [B5](../../../functional_block_indicator_status_power/example/example_0176/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 220mA/50V/3.5Ω | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0073/README.md), [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0074/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10nF + 1 more | [B9](../../../functional_block_analog_capacitor/example/example_0841/README.md), [B10](../../../functional_block_analog_capacitor/example/example_0842/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0843/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 3A/40V/500mV | [B12](../../../functional_block_analog_diode/example/example_0357/README.md), [B13](../../../functional_block_analog_diode/example/example_0358/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 100k · 10k + 1 more | [B14](../../../functional_block_analog_rail_bias/example/example_0958/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_0959/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_0960/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_0961/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 2.2k · 100k | [B18](../../../functional_block_analog_resistor/example/example_0569/README.md), [B19](../../../functional_block_analog_resistor/example/example_0570/README.md), [B20](../../../functional_block_analog_resistor/example/example_0571/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | 20V/4.2A/52mΩ/1.4W · 220mA/50V/3.5Ω + 2 more | [B21](../../../functional_block_analog_transistor/example/example_0167/README.md), [B22](../../../functional_block_analog_transistor/example/example_0168/README.md), [B23](../../../functional_block_analog_transistor/example/example_0169/README.md), [B24](../../../functional_block_analog_transistor/example/example_0170/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 3 × JUMPER-SMT_2_NC_TRACE_SILK · JUMPER-SMT_2_NO_SILK + 1 more | [B25](../../../functional_block_configuration_strap/example/example_0523/README.md), [B26](../../../functional_block_configuration_strap/example/example_0524/README.md), [B27](../../../functional_block_configuration_strap/example/example_1046/README.md), [B28](../../../functional_block_configuration_strap/example/example_0525/README.md), [B29](../../../functional_block_configuration_strap/example/example_0526/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 10 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_1510/README.md), [B31](../../../functional_block_connector_header/example/example_1511/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | B1 · 32 pads · 2.54 mm | [B32](../../../functional_block_connector_header_arduino/example/example_0010/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | J2 · 20 pads | [B33](../../../functional_block_connector_header_xbee/example/example_0001/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | 2 × MOMENTARY-SWITCH-SPST-2-SMD-5.2MM-TALL · 2 × SWITCH-DPDT-SMD-AYZ0202 | [B34](../../../functional_block_input_switch/example/example_0465/README.md), [B35](../../../functional_block_input_switch/example/example_0584/README.md), [B36](../../../functional_block_input_switch/example/example_0466/README.md), [B37](../../../functional_block_input_switch/example/example_0467/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10nF + 3 more | [B38](../../../functional_block_power_supply_bypass/example/example_1051/README.md), [B39](../../../functional_block_power_supply_bypass/example/example_1191/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1192/README.md), [B41](../../../functional_block_power_supply_bypass/example/example_1020/README.md), [B44](../../../functional_block_power_supply_bypass/example/example_1195/README.md) |
| [3.3V_VREG rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 22uF | [B42](../../../functional_block_power_supply_bypass/example/example_0980/README.md), [B43](../../../functional_block_power_supply_bypass/example/example_0980/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 3.9UH | [B45](../../../functional_block_power_supply_inductor/example/example_0043/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/ap63203/README.md) | U2 · AP63203 | [B46](../../../functional_block_power_supply_switching_converter_ap63203/example/example_0001/README.md) |
<!-- pattern-examples:end -->
