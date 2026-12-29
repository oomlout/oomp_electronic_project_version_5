<!-- pattern-examples:start -->
# SparkFun Portability Shield · example_0025

[board_pattern_display](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fe42b9)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="fe42b9 modules">](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/README.md#inside-the-board)

Source · sparkfun · fe42b9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_portability_shield_spark_fun_portability_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/README.md) | U3 · MCP73831 | [B1](../../../functional_block_battery_charger/example/example_0065/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R15 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0346/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · Red | [B3](../../../functional_block_indicator_status_power/example/example_0371/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · Yellow | [B4](../../../functional_block_indicator_activity/example/example_0990/README.md) |
| [Oled](../../../../navigation/functional_block/display/oled/README.md) | U5 · OLED_1.3"<br>Local bypass C7 · Local bypass C8 | [B5](../../../functional_block_display_oled/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C9 · Output bypass C10 · Output bypass C16 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0158/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 1.0uF · 2 × 4.7uF + 2 more | [B7](../../../functional_block_analog_capacitor/example/example_1179/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1845/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1850/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1846/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1847/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1848/README.md), [B13](../../../functional_block_analog_capacitor/example/example_1849/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 8 × 10k · 100k + 1 more | [B14](../../../functional_block_analog_rail_bias/example/example_2217/README.md), [B15](../../../functional_block_analog_rail_bias/example/example_2218/README.md), [B16](../../../functional_block_analog_rail_bias/example/example_2219/README.md), [B17](../../../functional_block_analog_rail_bias/example/example_2220/README.md), [B18](../../../functional_block_analog_rail_bias/example/example_2221/README.md), [B19](../../../functional_block_analog_rail_bias/example/example_2222/README.md), [B20](../../../functional_block_analog_rail_bias/example/example_2223/README.md), [B21](../../../functional_block_analog_rail_bias/example/example_2224/README.md), [B22](../../../functional_block_analog_rail_bias/example/example_2225/README.md), [B23](../../../functional_block_analog_rail_bias/example/example_2226/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R17 · 100k | [B24](../../../functional_block_analog_resistor/example/example_1409/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U2 · MAX17048 | [B25](../../../functional_block_battery_fuel_gauge/example/example_0033/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | D/C · MEAS | [B26](../../../functional_block_configuration_strap/example/example_1197/README.md), [B27](../../../functional_block_configuration_strap/example/example_1198/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | J3 · 2 pads · 2 mm | [B28](../../../functional_block_connector_battery/example/example_0081/README.md) |
| [SPI header](../../../../navigation/functional_block/connector/spi/header/2_54_mm/README.md) | J4 · 9 pads · 2.54 mm | [B29](../../../functional_block_connector_contact/example/example_0454/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J2 · 10 pads · 2.54 mm | [B30](../../../functional_block_connector_contact/example/example_0455/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | Nav Switch · SPDT_Slide_SMD_6.7x2.6mm | [B31](../../../functional_block_input_switch/example/example_0746/README.md), [B32](../../../functional_block_input_switch/example/example_0747/README.md) |
| [Io expander](../../../../navigation/functional_block/logic/io_expander/README.md) | U4 · PCA9554PW<br>Local bypass C13 (inferred) | [B33](../../../functional_block_logic_io_expander/example/example_0002/README.md), [B35](../../../functional_block_power_supply_bypass/example/example_1023/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J1 · microSD_Friction | [B34](../../../functional_block_memory_removable/example/example_0115/README.md) |
| [3.3V_P rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B36](../../../functional_block_power_supply_bypass/example/example_1023/README.md), [B37](../../../functional_block_power_supply_bypass/example/example_1026/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 4.7uF | [B38](../../../functional_block_power_supply_bypass/example/example_1462/README.md) |
| [Polarity](../../../../navigation/functional_block/power_supply/polarity/README.md) | U7 · LM66200 | [B39](../../../functional_block_power_supply_polarity/example/example_0004/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10k | [B40](../../../functional_block_programming_reset_bias/example/example_0183/README.md) |
<!-- pattern-examples:end -->
