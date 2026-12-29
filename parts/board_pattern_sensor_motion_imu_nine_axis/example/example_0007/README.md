<!-- pattern-examples:start -->
# mpu 9150 breakout · example_0007

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_mpu_9150_breakout_mpu_9150_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=572a01)

[<img src="../../../oomp_project_github_sparkfun_mpu_9150_breakout_mpu_9150_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="572a01 modules">](../../../oomp_project_github_sparkfun_mpu_9150_breakout_mpu_9150_breakout_current/README.md#inside-the-board)

Source · sparkfun · 572a01 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_mpu_9150_breakout_mpu_9150_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0322/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/mpu9150/README.md) | U1 · MPU-9150<br>Local bypass C3 | [B2](../../../functional_block_sensor_motion_mpu9150/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 2.2nF | [B3](../../../functional_block_analog_capacitor/example/example_1061/README.md), [B4](../../../functional_block_analog_capacitor/example/example_1062/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER_2WAYPASTE2&amp;3 | [B5](../../../functional_block_configuration_address/example/example_0184/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPERTRACE | [B6](../../../functional_block_configuration_strap/example/example_0476/README.md), [B7](../../../functional_block_configuration_strap/example/example_0477/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 11 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1884/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1uF | [B9](../../../functional_block_power_supply_bypass/example/example_1388/README.md) |
<!-- pattern-examples:end -->
