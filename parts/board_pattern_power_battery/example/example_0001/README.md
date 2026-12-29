<!-- pattern-examples:start -->
# Spark Fun Li Power Shield · example_0001

[board_pattern_power_battery](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=319c6a)

[<img src="../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="319c6a modules">](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/README.md#inside-the-board)

Source · sparkfun · 319c6a · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_li_power_shield_spark_fun_li_power_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B1](../../../functional_block_indicator_status_power/example/example_0193/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · RED | [B2](../../../functional_block_indicator_activity/example/example_0459/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) | VREG0 · MIC5205-3.3V | [B3](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF · 10uF + 2 more | [B4](../../../functional_block_analog_capacitor/example/example_0915/README.md), [B5](../../../functional_block_analog_capacitor/example/example_0916/README.md), [B6](../../../functional_block_analog_capacitor/example/example_0917/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0918/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1378/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10k · 200k + 4 more | [B9](../../../functional_block_analog_rail_bias/example/example_1063/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1064/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_1065/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_1066/README.md), [B13](../../../functional_block_analog_rail_bias/example/example_1067/README.md), [B14](../../../functional_block_analog_rail_bias/example/example_1068/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10k · 1k + 1 more | [B15](../../../functional_block_analog_resistor/example/example_0629/README.md), [B16](../../../functional_block_analog_resistor/example/example_0630/README.md), [B17](../../../functional_block_analog_resistor/example/example_0631/README.md), [B18](../../../functional_block_analog_resistor/example/example_0632/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831 | [B19](../../../functional_block_battery_charger/example/example_0035/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U1 · MAX17043G+U | [B20](../../../functional_block_battery_fuel_gauge/example/example_0014/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | PS · SCL + 2 more | [B21](../../../functional_block_configuration_strap/example/example_0565/README.md), [B22](../../../functional_block_configuration_strap/example/example_0566/README.md), [B23](../../../functional_block_configuration_strap/example/example_0567/README.md), [B24](../../../functional_block_configuration_strap/example/example_0568/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP13 · 2 pads · 2 mm | [B25](../../../functional_block_connector_battery/example/example_0045/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_1627/README.md), [B27](../../../functional_block_connector_header/example/example_1628/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B28](../../../functional_block_connector_header/example/example_1629/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP7 · 6 pads · 2.54 mm | [B29](../../../functional_block_connector_header/example/example_1630/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_1631/README.md), [B31](../../../functional_block_connector_header/example/example_1632/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U4 · 32 pads · 2.54 mm | [B32](../../../functional_block_connector_header_arduino/example/example_0014/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP11 · USBSMD | [B33](../../../functional_block_connector_usb/example/example_0216/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · SWITCH-SPDT-SMD-A | [B34](../../../functional_block_input_switch/example/example_0503/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10nF | [B35](../../../functional_block_power_supply_bypass/example/example_1006/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 22uF | [B36](../../../functional_block_power_supply_bypass/example/example_1007/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C8 · 4.7uF | [B37](../../../functional_block_power_supply_bypass/example/example_1008/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 4.7uH, 1.2A | [B38](../../../functional_block_power_supply_inductor/example/example_0045/README.md) |
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/tps61200/README.md) | U2 · TPS61200 | [B39](../../../functional_block_power_supply_switching_converter_tps61200/example/example_0001/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3X5 | [B40](../../../functional_block_test_contact/example/example_0629/README.md), [B41](../../../functional_block_test_contact/example/example_0689/README.md) |
<!-- pattern-examples:end -->
