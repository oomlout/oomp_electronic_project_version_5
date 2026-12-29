<!-- pattern-examples:start -->
# Adafruit VCNL4030 Proximity and Lux Breakout · example_0002

[board_pattern_sensor_optical_proximity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vcnl4030_proximity_and_lux_sensor_pcb_adafruit_vcnl4030_proximity_and_lux_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=15c4c0)

[<img src="../../../oomp_project_github_adafruit_adafruit_vcnl4030_proximity_and_lux_sensor_pcb_adafruit_vcnl4030_proximity_and_lux_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="15c4c0 modules">](../../../oomp_project_github_adafruit_adafruit_vcnl4030_proximity_and_lux_sensor_pcb_adafruit_vcnl4030_proximity_and_lux_breakout_current/README.md#inside-the-board)

Source · adafruit · 15c4c0 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vcnl4030_proximity_and_lux_sensor_pcb_adafruit_vcnl4030_proximity_and_lux_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 4.7K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0028/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0105/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0004/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vcnl4030/README.md) | U1 · VCNL4030X01<br>Local bypass C1 | [B6](../../../functional_block_sensor_optical_vcnl4030/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0205/README.md) |
<!-- pattern-examples:end -->
