<!-- pattern-examples:start -->
# Red Bot Accelerometer · example_0015

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_red_bot_accelerometer_red_bot_accelerometer_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=517830)

[<img src="../../../oomp_project_github_sparkfun_red_bot_accelerometer_red_bot_accelerometer_current/oomp_normalized/presentation/module_square.svg" width="540" alt="517830 modules">](../../../oomp_project_github_sparkfun_red_bot_accelerometer_red_bot_accelerometer_current/README.md#inside-the-board)

Source · sparkfun · 517830 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_red_bot_accelerometer_red_bot_accelerometer_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R10 · 10k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0182/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 220mA/50V/3.5Ω | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0083/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0084/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic520533/README.md) | U2 · MIC5205-3.3V<br>Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_mic520533/example/example_0004/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/mma8452/README.md) | U1 · MMA8452Q<br>Local bypass C1 | [B5](../../../functional_block_sensor_motion_mma8452/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 0.1uF | [B6](../../../functional_block_analog_capacitor/example/example_1054/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R1 · 10k | [B7](../../../functional_block_configuration_address_bias/example/example_0049/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | M03X2FEMALE_SMD · M03X2SMT | [B8](../../../functional_block_connector_contact/example/example_0164/README.md), [B9](../../../functional_block_connector_contact/example/example_0165/README.md) |
<!-- pattern-examples:end -->
