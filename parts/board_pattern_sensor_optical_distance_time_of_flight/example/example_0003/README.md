<!-- pattern-examples:start -->
# Adafruit VL530 X STEMMA QT · example_0003

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=188ece)

[<img src="../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="188ece modules">](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · 188ece · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl530_x_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0025/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R7 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0037/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0011/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0005/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lp5907/README.md) | U3 · LP5907-2.8<br>Input bypass C4 · Output bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator_lp5907/example/example_0001/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl53l0x/README.md) | U1 · VL53L0X<br>Local bypass C6 (inferred) | [B6](../../../functional_block_sensor_optical_vl53l0x/example/example_0001/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0112/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0057/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0075/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0076/README.md) |
<!-- pattern-examples:end -->
