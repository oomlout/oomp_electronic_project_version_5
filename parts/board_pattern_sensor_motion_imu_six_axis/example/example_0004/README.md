<!-- pattern-examples:start -->
# SparkFun 6DoF IMU Breakout - BMI330 (Qwiic) · example_0004

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=130274)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/oomp_normalized/presentation/module_square.svg" width="540" alt="130274 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/README.md#inside-the-board)

Source · sparkfun · 130274 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_imu_bmi330_spark_fun_qwiic_imu_bmi330_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0023/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0112/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B3](../../../functional_block_indicator_status_power/example/example_0213/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/bmi330/README.md) | U1 · BMI330<br>Local bypass C3 · Local bypass C4 | [B4](../../../functional_block_sensor_motion_bmi330/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B5](../../../functional_block_analog_rail_bias/example/example_0914/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0915/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | ADDR · ~{CS} | [B7](../../../functional_block_configuration_strap/example/example_0497/README.md), [B8](../../../functional_block_configuration_strap/example/example_0498/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J4 · 2 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1419/README.md) |
<!-- pattern-examples:end -->
