<!-- pattern-examples:start -->
# Spark Fun IMU Breakout ICM 20948 · example_0014

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=97405e)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/oomp_normalized/presentation/module_square.svg" width="540" alt="97405e modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/README.md#inside-the-board)

Source · sparkfun · 97405e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_9_do_f_imu_breakout_spark_fun_imu_breakout_icm_20948_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/icm20948/README.md) | U2 · 9DoF IMU<br>Local bypass C1 · Local bypass C2 | [B1](../../../functional_block_sensor_motion_icm20948/example/example_0003/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0129/README.md) |
| [Dual channel](../../../../navigation/functional_block/level_translation/mosfet/dual_channel/README.md) | 4 × 20V/0.2A/8MHz/1.2Ω/1Vth | [B3](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0001/README.md), [B4](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0002/README.md), [B5](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0003/README.md), [B6](../../../functional_block_level_translation_mosfet_dual_channel/example/example_0004/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 2.2k | [B7](../../../functional_block_communication_i2c_pullups/example/example_0251/README.md), [B8](../../../functional_block_communication_i2c_pullups/example/example_0252/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B9](../../../functional_block_indicator_status_power/example/example_0286/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) | U3 · 1.8V/100mA<br>Input bypass C4 | [B10](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0008/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP2 · ADR | [B11](../../../functional_block_configuration_address/example/example_0222/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J3 · 6 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_2396/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J4 · 6 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_2397/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · 1.8V | [B14](../../../functional_block_test_contact/example/example_0869/README.md) |
<!-- pattern-examples:end -->
