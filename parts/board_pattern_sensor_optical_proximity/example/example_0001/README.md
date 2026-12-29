<!-- pattern-examples:start -->
# LTR-507ALS Breakout · example_0001

[board_pattern_sensor_optical_proximity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=059356)

[<img src="../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/oomp_normalized/presentation/module_square.svg" width="540" alt="059356 modules">](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/README.md#inside-the-board)

Source · soldered_electronics · 059356 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_digital_light_proximity_sensor_ltr_507_als_breakout_hardware_design_sensor_light_ltr507als_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K2 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0089/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0090/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U1 · NMOS-DUAL | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0055/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218<br>Output bypass C4 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0036/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/ltr507/README.md) | U2 · LTR-507ALS-01<br>Local bypass C1 · Local bypass C2 | [B6](../../../functional_block_sensor_optical_ltr507/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 2u2 | [B7](../../../functional_block_analog_capacitor/example/example_0712/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10k | [B8](../../../functional_block_analog_rail_bias/example/example_0764/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JUMPER_3_RIGHT · SMD-JUMPER-CONNECTED_TRACE_SLODERMASK + 1 more | [B9](../../../functional_block_configuration_strap/example/example_0410/README.md), [B10](../../../functional_block_configuration_strap/example/example_0413/README.md), [B11](../../../functional_block_configuration_strap/example/example_0414/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | K1 · 3 pads | [B12](../../../functional_block_connector_header/example/example_1295/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | K3 · 4 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1314/README.md) |
<!-- pattern-examples:end -->
