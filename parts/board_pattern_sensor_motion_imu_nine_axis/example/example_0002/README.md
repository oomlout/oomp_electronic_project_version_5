<!-- pattern-examples:start -->
# Photon IMU Shield · example_0002

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=04c8a8)

[<img src="../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="04c8a8 modules">](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/README.md#inside-the-board)

Source · sparkfun · 04c8a8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 10K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0103/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) | U1 · LSM9DS1<br>Local bypass C1 · Local bypass C2 · Local bypass C4 | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10nF | [B3](../../../functional_block_analog_capacitor/example/example_0768/README.md), [B4](../../../functional_block_analog_capacitor/example/example_0769/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 4 × 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0827/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0828/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0829/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0830/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 6 × JUMPER-PAD-3-2OF3_NC_BY_TRACE_SMALL | [B9](../../../functional_block_configuration_strap/example/example_0456/README.md), [B10](../../../functional_block_configuration_strap/example/example_0457/README.md), [B11](../../../functional_block_configuration_strap/example/example_0458/README.md), [B12](../../../functional_block_configuration_strap/example/example_0459/README.md), [B13](../../../functional_block_configuration_strap/example/example_0460/README.md), [B14](../../../functional_block_configuration_strap/example/example_0461/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1336/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/README.md) | JP1 · 48 pads | [B16](../../../functional_block_connector_host_photon/example/example_0001/README.md) |
<!-- pattern-examples:end -->
