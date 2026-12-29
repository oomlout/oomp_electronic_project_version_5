<!-- pattern-examples:start -->
# Adafruit L3 GD20 H Breakout · example_0001

[board_pattern_sensor_motion_angular_velocity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=03f763)

[<img src="../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="03f763 modules">](../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/README.md#inside-the-board)

Source · adafruit · 03f763 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_l3_gd20_breakout_pcb_adafruit_l3_gd20_h_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/l3gd20/README.md) | IC2 · LGD20H<br>Local bypass C4 | [B1](../../../functional_block_sensor_motion_l3gd20/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | D1 · 1N4148 | [B2](../../../functional_block_level_translation_diode/example/example_0001/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0001/README.md), [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5225/README.md) | IC1 · MIC5225-3.3<br>Input bypass C5 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_mic5225/example/example_0002/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R7 · 10K | [B6](../../../functional_block_configuration_address_bias/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 9 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0023/README.md) |
<!-- pattern-examples:end -->
