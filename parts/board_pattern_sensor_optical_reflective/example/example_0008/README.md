<!-- pattern-examples:start -->
# Obstacle Sensor easyC · example_0008

[board_pattern_sensor_optical_reflective](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_obstacle_sensor_with_easy_c_hardware_design_sensor_obstacle_easyc_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ccb118)

[<img src="../../../oomp_project_github_soldered_electronics_obstacle_sensor_with_easy_c_hardware_design_sensor_obstacle_easyc_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ccb118 modules">](../../../oomp_project_github_soldered_electronics_obstacle_sensor_with_easy_c_hardware_design_sensor_obstacle_easyc_current/README.md#inside-the-board)

Source · soldered_electronics · ccb118 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_obstacle_sensor_with_easy_c_hardware_design_sensor_obstacle_easyc_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tcrt5000/README.md) | U1 · tcrt5000L | [B1](../../../functional_block_sensor_optical_tcrt5000/example/example_0002/README.md) |
| [Easyc · I²C](../../../../navigation/functional_block/connector/i2c/easyc/README.md) | K1 · easyC-SMD | [B2](../../../functional_block_connector_i2c_easyc/example/example_0006/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D1 · purple | [B3](../../../functional_block_indicator_activity/example/example_0354/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 10k | [B4](../../../functional_block_communication_i2c_pullups/example/example_0093/README.md) |
| [Microcontroller](../../../../navigation/functional_block/controller/microcontroller/attiny404/README.md) | U2 · ATTINY404-SSNR<br>Local bypass C2 | [B5](../../../functional_block_controller_microcontroller_attiny404/example/example_0004/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | K4 · DSHP03TS-S | [B6](../../../functional_block_configuration_address/example/example_0134/README.md) |
| [Updi](../../../../navigation/functional_block/programming/updi/README.md) | K2 · HEADER-UPDI | [B7](../../../functional_block_programming_updi/example/example_0003/README.md) |
<!-- pattern-examples:end -->
