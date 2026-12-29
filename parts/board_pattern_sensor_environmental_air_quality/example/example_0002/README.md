<!-- pattern-examples:start -->
# CCS811 Breakout · example_0002

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_air_quality_sensor_ccs811_breakout_hardware_design_sensor_air_quality_ccs811_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=27af3f)

[<img src="../../../oomp_project_github_soldered_electronics_air_quality_sensor_ccs811_breakout_hardware_design_sensor_air_quality_ccs811_current/oomp_normalized/presentation/module_square.svg" width="540" alt="27af3f modules">](../../../oomp_project_github_soldered_electronics_air_quality_sensor_ccs811_breakout_hardware_design_sensor_air_quality_ccs811_current/README.md#inside-the-board)

Source · soldered_electronics · 27af3f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_air_quality_sensor_ccs811_breakout_hardware_design_sensor_air_quality_ccs811_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K3 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0089/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0090/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U1 · NMOS-DUAL | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0055/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218<br>Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0035/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ccs811/README.md) | U2 · CCS811B-JOPR<br>Local bypass C1 | [B6](../../../functional_block_sensor_environmental_ccs811/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C2 · 2.2uF | [B7](../../../functional_block_analog_capacitor/example/example_0709/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 4.7k | [B8](../../../functional_block_analog_rail_bias/example/example_0765/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0767/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0766/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SMD_JUMPER · SMD-JUMPER-CONNECTED_TRACE_SLODERMASK | [B11](../../../functional_block_configuration_strap/example/example_0413/README.md), [B12](../../../functional_block_configuration_strap/example/example_0411/README.md), [B13](../../../functional_block_configuration_strap/example/example_0414/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | K1 · 2 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1300/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | K2 · 4 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1314/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R2 · 4.7k | [B16](../../../functional_block_programming_reset_bias/example/example_0077/README.md) |
<!-- pattern-examples:end -->
