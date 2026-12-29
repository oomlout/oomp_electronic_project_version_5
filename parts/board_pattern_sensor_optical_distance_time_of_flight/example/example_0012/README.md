<!-- pattern-examples:start -->
# Adafruit VL53L5CX Time-of-Flight Distance 8x8 Pixel Camera - STEMMA QT / Qwiic · example_0012

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8bb123)

[<img src="../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8bb123 modules">](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/README.md#inside-the-board)

Source · adafruit · 8bb123 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vl53_l5_cx_time_of_flight_pcb_adafruit_vl53_l5_cx_time_of_flight_rev_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0109/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 47K Pack · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0157/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0158/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D2 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0068/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0029/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U3 · AP2127K-3.3<br>Input bypass C4 · Output bypass C5 (inferred) | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0017/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0524/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl53lc5/README.md) | X1 · VL53LC5 | [B7](../../../functional_block_sensor_optical_vl53lc5/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B8](../../../functional_block_analog_diode/example/example_0173/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R1 · 22K | [B9](../../../functional_block_analog_resistor/example/example_0209/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP1 · 1 pads | [B10](../../../functional_block_connector_header/example/example_0696/README.md) |
<!-- pattern-examples:end -->
