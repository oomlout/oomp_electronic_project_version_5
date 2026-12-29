<!-- pattern-examples:start -->
# Adaruit ICM20649 · example_0001

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=06265c)

[<img src="../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/oomp_normalized/presentation/module_square.svg" width="540" alt="06265c modules">](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/README.md#inside-the-board)

Source · adafruit · 06265c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_icm20649_pcb_adaruit_icm20649_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0009/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0008/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C5 · Output bypass C6 (inferred) | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0043/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/icm20649/README.md) | U$7 · ICM-20649QFN3MM | [B6](../../../functional_block_sensor_motion_icm20649/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C2 · 0.1uF | [B7](../../../functional_block_analog_capacitor/example/example_0437/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1n4148 | [B8](../../../functional_block_analog_diode/example/example_0010/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | FSYNC · SOLDERJUMPER | [B9](../../../functional_block_configuration_strap/example/example_0014/README.md), [B10](../../../functional_block_configuration_strap/example/example_0015/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0028/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B12](../../../functional_block_indicator_status/example/example_0001/README.md) |
<!-- pattern-examples:end -->
