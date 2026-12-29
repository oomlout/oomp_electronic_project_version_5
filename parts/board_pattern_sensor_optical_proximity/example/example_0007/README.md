<!-- pattern-examples:start -->
# Adafruit VCNL4200 Long Distance IR Sensor Breakout · example_0007

[board_pattern_sensor_optical_proximity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abc78d)

[<img src="../../../oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="abc78d modules">](../../../oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/README.md#inside-the-board)

Source · adafruit · abc78d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vcnl4200_breakout_pcb_adafruit_vcnl4200_long_distance_ir_sensor_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R7 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0092/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q4 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Input bypass C4 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0020/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vcnl4200/README.md) | IC1 · VCNL4200<br>Local bypass C1 | [B6](../../../functional_block_sensor_optical_vcnl4200/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10K · 1K + 1 more | [B7](../../../functional_block_analog_rail_bias/example/example_0489/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0490/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0491/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q1 · AO3401 | [B10](../../../functional_block_analog_transistor/example/example_0062/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0679/README.md) |
<!-- pattern-examples:end -->
