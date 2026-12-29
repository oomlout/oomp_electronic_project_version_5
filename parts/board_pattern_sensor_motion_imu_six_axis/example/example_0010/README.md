<!-- pattern-examples:start -->
# LSM6 DS3 Breakout · example_0010

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6b6528)

[<img src="../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6b6528 modules">](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/README.md#inside-the-board)

Source · sparkfun · 6b6528 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0205/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6ds3/README.md) | U2 · LSM6DS3<br>Local bypass C3 · Local bypass C4 | [B2](../../../functional_block_sensor_motion_lsm6ds3/example/example_0003/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 10K | [B3](../../../functional_block_analog_rail_bias/example/example_1394/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-PAD-2-NC_BY_TRACE | [B4](../../../functional_block_configuration_strap/example/example_0726/README.md), [B5](../../../functional_block_configuration_strap/example/example_0727/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE | [B6](../../../functional_block_configuration_address/example/example_0193/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | JP2 · 1 pads | [B7](../../../functional_block_connector_header/example/example_2033/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | JP11 · 1 pads | [B8](../../../functional_block_connector_header/example/example_2035/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 5 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_2036/README.md), [B10](../../../functional_block_connector_header/example/example_2034/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · RES-07859 | [B11](../../../functional_block_power_supply_inductor/example/example_0059/README.md) |
<!-- pattern-examples:end -->
