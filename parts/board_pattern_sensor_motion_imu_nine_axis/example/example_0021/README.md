<!-- pattern-examples:start -->
# Adafuit 9 DOF · example_0021

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc82e3)

[<img src="../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/oomp_normalized/presentation/module_square.svg" width="540" alt="dc82e3 modules">](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/README.md#inside-the-board)

Source · adafruit · dc82e3 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_9_dof_and_10_dof_pcbs_adafuit_9_dof_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0059/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0060/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U4 · MIC5225-3.3<br>Input bypass C9 · Output bypass C8 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0028/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/l3gd20/README.md) | U1 · L3GD20<br>Local bypass C3 | [B4](../../../functional_block_sensor_motion_l3gd20/example/example_0003/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm303dlhc/README.md) | U2 · LSM303DLHC<br>Local bypass C5 | [B5](../../../functional_block_sensor_motion_lsm303dlhc/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.22µF · 10nF + 2 more | [B6](../../../functional_block_analog_capacitor/example/example_0495/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0496/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0497/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0498/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K | [B10](../../../functional_block_analog_rail_bias/example/example_0613/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0614/README.md), [B12](../../../functional_block_analog_rail_bias/example/example_0615/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 10 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1114/README.md) |
<!-- pattern-examples:end -->
