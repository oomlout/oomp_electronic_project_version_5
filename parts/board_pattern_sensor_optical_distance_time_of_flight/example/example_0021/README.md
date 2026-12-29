<!-- pattern-examples:start -->
# Adafruit VL6180 Time of Flight Sensor · example_0021

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=f81140)

[<img src="../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="f81140 modules">](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/README.md#inside-the-board)

Source · adafruit · f81140 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_time_of_flight_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0200/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R7 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0297/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0107/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0050/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/lp5907/README.md) | U3 · LP5907-2.8V<br>Input bypass C4 · Output bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator_lp5907/example/example_0005/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl6180x/README.md) | U1 · VL6180X<br>Local bypass C6 (inferred) | [B6](../../../functional_block_sensor_optical_vl6180x/example/example_0002/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0789/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0277/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0695/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0696/README.md) |
<!-- pattern-examples:end -->
