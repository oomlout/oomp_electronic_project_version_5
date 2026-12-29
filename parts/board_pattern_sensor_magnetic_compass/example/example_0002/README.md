<!-- pattern-examples:start -->
# Spark Fun LSM303 C 6 DOF IMU Breakout · example_0002

[board_pattern_sensor_magnetic_compass](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f2db9)

[<img src="../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3f2db9 modules">](../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/README.md#inside-the-board)

Source · sparkfun · 3f2db9 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lsm303_c_6_dof_imu_breakout_spark_fun_lsm303_c_6_dof_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0159/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm303c/README.md) | U1 · LSM303C<br>Local bypass C2 | [B2](../../../functional_block_sensor_motion_lsm303c/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B3](../../../functional_block_analog_capacitor/example/example_0985/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K · 68 | [B4](../../../functional_block_analog_rail_bias/example/example_1165/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_1166/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_1167/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ2 · JUMPER-PAD-2-NC_BY_TRACE | [B7](../../../functional_block_configuration_strap/example/example_0620/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1701/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1702/README.md) |
| [VDD rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B10](../../../functional_block_power_supply_bypass/example/example_1049/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · VDD_TP | [B11](../../../functional_block_test_contact/example/example_0677/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | U2 · LM3880 | [B12](../../../functional_block_unresolved_device/example/example_0126/README.md) |
<!-- pattern-examples:end -->
