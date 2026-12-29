<!-- pattern-examples:start -->
# Adafruit LSM303 AGR · example_0006

[board_pattern_sensor_magnetic_compass](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f567c0)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f567c0 modules">](../../../oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/README.md#inside-the-board)

Source · adafruit · f567c0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm303_agr_pcb_adafruit_lsm303_agr_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0198/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0295/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0067/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm303agr/README.md) | U$2 · LSM303AGR | [B6](../../../functional_block_sensor_motion_lsm303agr/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 220nF | [B7](../../../functional_block_analog_capacitor/example/example_0572/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP3 · 4 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1227/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B9](../../../functional_block_indicator_status/example/example_0354/README.md) |
<!-- pattern-examples:end -->
