<!-- pattern-examples:start -->
# Adafruit AS5600 Magnetic Angle Sensor · example_0002

[board_pattern_sensor_motion_angle](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f6ed41)

[<img src="../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f6ed41 modules">](../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/README.md#inside-the-board)

Source · adafruit · f6ed41 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_as5600_magnetic_angle_sensor_pcb_adafruit_as5600_magnetic_angle_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0199/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0132/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0004/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/as5600/README.md) | X1 · AS5600 | [B6](../../../functional_block_sensor_motion_as5600/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0694/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | DIR0 · SOLDERJUMPERCLOSED | [B8](../../../functional_block_configuration_strap/example/example_0400/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | PGO0 · TESTPOINTROUND1.5MM | [B9](../../../functional_block_test_contact/example/example_0426/README.md) |
<!-- pattern-examples:end -->
