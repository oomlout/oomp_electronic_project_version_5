<!-- pattern-examples:start -->
# Adafruit VL6180 X · example_0008

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_x_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=43ac18)

[<img src="../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_x_current/oomp_normalized/presentation/module_square.svg" width="540" alt="43ac18 modules">](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_x_current/README.md#inside-the-board)

Source · adafruit · 43ac18 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vl6180_x_to_f_distance_sensor_pcb_adafruit_vl6180_x_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0014/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0015/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522528/README.md) | U2 · MIC5225_2.8V<br>Input bypass C3 · Output bypass C2 | [B3](../../../functional_block_power_supply_linear_regulator_mic522528/example/example_0001/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl6180x/README.md) | U1 · VL6180X<br>Local bypass C1 | [B4](../../../functional_block_sensor_optical_vl6180x/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B5](../../../functional_block_analog_diode/example/example_0086/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 47K | [B6](../../../functional_block_analog_rail_bias/example/example_0213/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0214/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0379/README.md) |
<!-- pattern-examples:end -->
