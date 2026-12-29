<!-- pattern-examples:start -->
# Spark Fun IMU Fusion Board · example_0012

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7a2636)

[<img src="../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7a2636 modules">](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/README.md#inside-the-board)

Source · sparkfun · 7a2636 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0219/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · 3.3V<br>Input bypass C8 · Output bypass C9 | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0083/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/adxl345/README.md) | U2 · ADXL345 | [B3](../../../functional_block_sensor_motion_adxl345/example/example_0003/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/imu3000/README.md) | U1 · IMU3000 | [B4](../../../functional_block_sensor_motion_imu3000/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 0.1uF · 10nF + 3 more | [B5](../../../functional_block_analog_capacitor/example/example_0791/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1231/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1059/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1059/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1234/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1232/README.md), [B11](../../../functional_block_analog_capacitor/example/example_0793/README.md), [B12](../../../functional_block_analog_capacitor/example/example_1233/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP8 · 7 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_2152/README.md) |
<!-- pattern-examples:end -->
