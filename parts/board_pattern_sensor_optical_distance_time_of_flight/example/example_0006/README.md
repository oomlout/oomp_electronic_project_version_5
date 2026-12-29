<!-- pattern-examples:start -->
# Spark Fun VL6180 Sensor · example_0006

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2bef46)

[<img src="../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2bef46 modules">](../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/README.md#inside-the-board)

Source · sparkfun · 2bef46 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_to_f_range_finder_sensor_vl6180_spark_fun_vl6180_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 2.2k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0138/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0079/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0080/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) | U3 · MIC5219 3.3V<br>Input bypass C4 | [B4](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0002/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl6180/README.md) | U1 · VL6180 | [B5](../../../functional_block_sensor_optical_vl6180/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 47k | [B6](../../../functional_block_analog_rail_bias/example/example_1056/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_1057/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 2 × 10k | [B8](../../../functional_block_analog_resistor/example/example_0626/README.md), [B9](../../../functional_block_analog_resistor/example/example_0627/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1600/README.md) |
| [2.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 4.7uF | [B11](../../../functional_block_power_supply_bypass/example/example_1003/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_1004/README.md) |
<!-- pattern-examples:end -->
