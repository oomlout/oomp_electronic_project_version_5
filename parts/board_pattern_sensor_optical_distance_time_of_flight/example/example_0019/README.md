<!-- pattern-examples:start -->
# Adafruit VL53 L0 X · example_0019

[board_pattern_sensor_optical_distance_time_of_flight](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4bd50)

[<img src="../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e4bd50 modules">](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/README.md#inside-the-board)

Source · adafruit · e4bd50 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vl53_l0_x_to_f_distance_sensor_pcb_adafruit_vl53_l0_x_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0064/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0065/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522528/README.md) | U2 · MIC5225_2.8V<br>Input bypass C1 · Output bypass C2 | [B3](../../../functional_block_power_supply_linear_regulator_mic522528/example/example_0002/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vl53l0x/README.md) | U1 · VL53L0X<br>Local bypass C3 (inferred) | [B4](../../../functional_block_sensor_optical_vl53l0x/example/example_0005/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_0741/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B5](../../../functional_block_analog_diode/example/example_0277/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B6](../../../functional_block_analog_rail_bias/example/example_0640/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0641/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1149/README.md) |
<!-- pattern-examples:end -->
