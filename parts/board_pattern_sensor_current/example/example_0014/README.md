<!-- pattern-examples:start -->
# INA219 Breakout · example_0014

[board_pattern_sensor_current](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a23334)

[<img src="../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a23334 modules">](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/README.md#inside-the-board)

Source · soldered_electronics · a23334 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_voltage_current_sensor_ina219_breakout_hardware_design_sensor_power_ina219_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K2 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0005/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/shunt/README.md) | R5 · 0R1 | [B2](../../../functional_block_sensor_current_shunt/example/example_0006/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0091/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/ina219/README.md) | U1 · INA219 | [B4](../../../functional_block_sensor_current_ina219/example/example_0004/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B5](../../../functional_block_analog_rail_bias/example/example_0770/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0771/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | 2 × SMD_JUMPER | [B7](../../../functional_block_configuration_address/example/example_0132/README.md), [B8](../../../functional_block_configuration_address/example/example_0133/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | K1 · TERMINAL_KF235-5.0-2P | [B9](../../../functional_block_connector_terminal/example/example_0154/README.md) |
<!-- pattern-examples:end -->
