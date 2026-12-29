<!-- pattern-examples:start -->
# Weather Shield · example_0002

[board_pattern_sensor_environmental_weather](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=59aae8)

[<img src="../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="59aae8 modules">](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/README.md#inside-the-board)

Source · sparkfun · 59aae8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_weather_shield_weather_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Voltage divider](../../../../navigation/functional_block/analog/voltage_divider/README.md) | R8 · 3.9K | [B1](../../../functional_block_analog_voltage_divider/example/example_0003/README.md) |
| [Transient suppression](../../../../navigation/functional_block/protection/transient_suppression/README.md) | 3 × 250mA/100V | [B2](../../../functional_block_protection_transient_suppression/example/example_0050/README.md), [B3](../../../functional_block_protection_transient_suppression/example/example_0051/README.md), [B4](../../../functional_block_protection_transient_suppression/example/example_0052/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | BLUE · GREEN | [B5](../../../functional_block_indicator_activity/example/example_0562/README.md), [B6](../../../functional_block_indicator_activity/example/example_0563/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 200mA/50V | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0085/README.md), [B8](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0086/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5205/README.md) | U6 · 3.3V/150mA<br>Input bypass C13 · Output bypass C14 | [B9](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0008/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/mpl3115a2/README.md) | U4 · MPL3115A2LGA8<br>Local bypass C7 (inferred) · Local bypass C8 | [B10](../../../functional_block_sensor_environmental_mpl3115a2/example/example_0003/README.md), [B28](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/si7021/README.md) | U5 · SI7021<br>Local bypass C5 | [B11](../../../functional_block_sensor_environmental_si7021/example/example_0003/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/alspt19/README.md) | U3 · ALS-PT19 | [B12](../../../functional_block_sensor_optical_alspt19/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C6 · 0.1uF | [B13](../../../functional_block_analog_capacitor/example/example_1078/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 1K · 2 × 4.7K + 1 more | [B14](../../../functional_block_analog_rail_bias/example/example_1284/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_1285/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_1286/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_1287/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_1288/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_1289/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP1 · JUMPER-PAD-2-NO | [B20](../../../functional_block_configuration_strap/example/example_0671/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 · 32 pads · 2.54 mm | [B21](../../../functional_block_connector_arduino/example/example_0040/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | J1 · GP-735 | [B22](../../../functional_block_connector_contact/example/example_0170/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_1906/README.md) |
| [Modular](../../../../navigation/functional_block/connector/modular/README.md) | RJ11-RAIN · RJ11-WIND | [B24](../../../functional_block_connector_modular/example/example_0019/README.md), [B25](../../../functional_block_connector_modular/example/example_0020/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · DPDT | [B26](../../../functional_block_input_switch/example/example_0527/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 1.0uF | [B27](../../../functional_block_power_supply_bypass/example/example_1169/README.md), [B29](../../../functional_block_power_supply_bypass/example/example_1148/README.md) |
<!-- pattern-examples:end -->
