<!-- pattern-examples:start -->
# Spark Fun 9 Do F Sensor Stick · example_0008

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5be4aa)

[<img src="../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5be4aa modules">](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/README.md#inside-the-board)

Source · sparkfun · 5be4aa · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0190/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) | U1 · LSM9DS1<br>Local bypass C1 · Local bypass C2 · Local bypass C3 | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0003/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10nF | [B3](../../../functional_block_analog_capacitor/example/example_1094/README.md), [B4](../../../functional_block_analog_capacitor/example/example_1095/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | [B5](../../../functional_block_configuration_strap/example/example_0676/README.md), [B6](../../../functional_block_configuration_strap/example/example_0677/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J2 · 4 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_1935/README.md) |
<!-- pattern-examples:end -->
