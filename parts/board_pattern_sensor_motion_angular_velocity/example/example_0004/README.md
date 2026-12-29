<!-- pattern-examples:start -->
# Spark Fun Gyro Breakout L3 G4200 D · example_0004

[board_pattern_sensor_motion_angular_velocity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e8b4db)

[<img src="../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e8b4db modules">](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/README.md#inside-the-board)

Source · sparkfun · e8b4db · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 10k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0322/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/l3g4200d/README.md) | U1 · L3G4200D<br>Local bypass C1 (inferred) · Local bypass C2 | [B2](../../../functional_block_sensor_motion_l3g4200d/example/example_0001/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_1388/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 10nF · 470nF | [B3](../../../functional_block_analog_capacitor/example/example_1710/README.md), [B4](../../../functional_block_analog_capacitor/example/example_1711/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R1 · 10k | [B5](../../../functional_block_analog_resistor/example/example_1294/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · I2C-Add | [B6](../../../functional_block_configuration_address/example/example_0258/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | SJ2 · I2C-Mode | [B7](../../../functional_block_configuration_mode/example/example_0062/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_2847/README.md) |
<!-- pattern-examples:end -->
