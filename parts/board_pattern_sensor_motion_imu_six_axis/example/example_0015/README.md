<!-- pattern-examples:start -->
# Adfruit LSM6 DS33 · example_0015

[board_pattern_sensor_motion_imu_six_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_pcb_adfruit_lsm6_ds33_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bd17f2)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_pcb_adfruit_lsm6_ds33_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bd17f2 modules">](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_pcb_adfruit_lsm6_ds33_current/README.md#inside-the-board)

Source · adafruit · bd17f2 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_pcb_adfruit_lsm6_ds33_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0009/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0237/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 (inferred) | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0043/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm6ds33/README.md) | IC2 · LSM6DS33 | [B6](../../../functional_block_sensor_motion_lsm6ds33/example/example_0003/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0279/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | AD0 · SOLDERJUMPER | [B8](../../../functional_block_configuration_strap/example/example_0367/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0969/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B10](../../../functional_block_indicator_status/example/example_0310/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
<!-- pattern-examples:end -->
