<!-- pattern-examples:start -->
# APDS-9960 Breakout · example_0006

[board_pattern_sensor_optical_gesture](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c5614e)

[<img src="../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c5614e modules">](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/README.md#inside-the-board)

Source · soldered_electronics · c5614e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_color_and_gesture_sensor_apds_9960_breakout_hardware_design_sensor_color_gesture_apds9960_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K1 · easyC-SMD | [B1](../../../functional_block_connector_i2c_easyc/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0089/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0090/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | U2 · NMOS-DUAL | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0055/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · SE5218<br>Output bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0035/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/apds9960/README.md) | U1 · APDS-9960<br>Local bypass C1 · Local bypass C2 | [B6](../../../functional_block_sensor_optical_apds9960/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 1uF · 2.2uF | [B7](../../../functional_block_analog_capacitor/example/example_0708/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0709/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10k | [B9](../../../functional_block_analog_rail_bias/example/example_0769/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SMD-JUMPER-CONNECTED_TRACE_SLODERMASK · SMD_JUMPER | [B10](../../../functional_block_configuration_strap/example/example_0412/README.md), [B11](../../../functional_block_configuration_strap/example/example_0413/README.md), [B12](../../../functional_block_configuration_strap/example/example_0414/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | K4 · 3 pads | [B13](../../../functional_block_connector_header/example/example_1313/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | K2 · 4 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1314/README.md) |
<!-- pattern-examples:end -->
