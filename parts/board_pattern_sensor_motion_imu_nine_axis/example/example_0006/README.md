<!-- pattern-examples:start -->
# Adafruit LSM9 DS1 · example_0006

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm9_ds1_breakout_pcb_adafruit_lsm9_ds1_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4f4917)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm9_ds1_breakout_pcb_adafruit_lsm9_ds1_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4f4917 modules">](../../../oomp_project_github_adafruit_adafruit_lsm9_ds1_breakout_pcb_adafruit_lsm9_ds1_current/README.md#inside-the-board)

Source · adafruit · 4f4917 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm9_ds1_breakout_pcb_adafruit_lsm9_ds1_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0068/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 10k · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0100/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0024/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm9ds1/README.md) | IC1 · LSM9DS1<br>Local bypass C1 | [B7](../../../functional_block_sensor_motion_lsm9ds1/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.01uF · 0.22uF | [B8](../../../functional_block_analog_capacitor/example/example_0160/README.md), [B9](../../../functional_block_analog_capacitor/example/example_0161/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 3 × 1N4148 | [B10](../../../functional_block_analog_diode/example/example_0103/README.md), [B11](../../../functional_block_analog_diode/example/example_0104/README.md), [B12](../../../functional_block_analog_diode/example/example_0253/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B13](../../../functional_block_analog_rail_bias/example/example_0248/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 5 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_0431/README.md) |
<!-- pattern-examples:end -->
