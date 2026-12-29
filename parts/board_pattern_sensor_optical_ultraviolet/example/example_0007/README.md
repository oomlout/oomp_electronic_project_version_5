<!-- pattern-examples:start -->
# Adafruit Si1145 Breakout · example_0007

[board_pattern_sensor_optical_ultraviolet](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a39afc)

[<img src="../../../oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a39afc modules">](../../../oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/README.md#inside-the-board)

Source · adafruit · a39afc · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_si1145_light_sensor_pcb_adafruit_si1145_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0036/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0037/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C1 (inferred) | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0019/README.md), [B7](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/si1145/README.md) | U1 · SI1145 | [B4](../../../functional_block_sensor_optical_si1145/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B5](../../../functional_block_analog_rail_bias/example/example_0459/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_0794/README.md) |
<!-- pattern-examples:end -->
