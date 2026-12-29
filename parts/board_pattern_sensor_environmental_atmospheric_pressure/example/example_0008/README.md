<!-- pattern-examples:start -->
# BMP388 Breakout · example_0008

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4b1a72)

[<img src="../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4b1a72 modules">](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/README.md#inside-the-board)

Source · soldered_electronics · 4b1a72 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_pressure_temperature_sensor_bmp388_breakout_hardware_design_sensor_pressure_temp_bmp388_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K1 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0002/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0087/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0088/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U2 · NMOS-DUAL | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0053/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218ALG<br>Input bypass C3 · Output bypass C4 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0033/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp388/README.md) | U1 · BMP388 | [B6](../../../functional_block_sensor_environmental_bmp388/example/example_0003/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 10k | [B7](../../../functional_block_analog_rail_bias/example/example_0768/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0769/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP2 · SMD_JUMPER | [B9](../../../functional_block_configuration_address/example/example_0131/README.md) |
| [Supply select](../../../../navigation/functional_block/configuration/supply_select/README.md) | SMD-JUMPER-CONNECTED_TRACE_SOLDERMASK · SMD_JUMPER | [B10](../../../functional_block_configuration_supply_select/example/example_0008/README.md), [B11](../../../functional_block_configuration_supply_select/example/example_0009/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | K3 · 1 pads | [B12](../../../functional_block_connector_header/example/example_1303/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | K2 · 4 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1304/README.md) |
| [3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 2 × 100n | [B14](../../../functional_block_power_supply_bypass/example/example_0887/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0887/README.md) |
<!-- pattern-examples:end -->
