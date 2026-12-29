<!-- pattern-examples:start -->
# Adafruit LSM6DSOW 6 DoF Accelerometer and Gyroscope - STEMMA QT / Qwiic · example_0009

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsow_rev_b_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=674634)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsow_rev_b_current/oomp_normalized/presentation/module_square.svg" width="540" alt="674634 modules">](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsow_rev_b_current/README.md#inside-the-board)

Source · adafruit · 674634 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm6_dsox_pcb_adafruit_lsm6_dsow_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0080/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0110/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0111/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0020/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0012/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6dsow/README.md) | U1 · LSM6DSOW<br>Local bypass C3 | [B6](../../../functional_block_sensor_motion_lsm6dsow/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0115/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER | [B8](../../../functional_block_configuration_strap/example/example_0155/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0526/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B10](../../../functional_block_indicator_status/example/example_0139/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0428/README.md) |
<!-- pattern-examples:end -->
