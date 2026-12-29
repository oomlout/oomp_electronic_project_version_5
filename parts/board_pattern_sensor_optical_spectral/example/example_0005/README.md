<!-- pattern-examples:start -->
# Adafruit AS7343 14 Channel Light Color Sensor Breakout · example_0005

[board_pattern_sensor_optical_spectral](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_as7343_14_channel_light_color_sensor_pcb_adafruit_as7343_14_channel_light_color_sensor_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a2f44d)

[<img src="../../../oomp_project_github_adafruit_adafruit_as7343_14_channel_light_color_sensor_pcb_adafruit_as7343_14_channel_light_color_sensor_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a2f44d modules">](../../../oomp_project_github_adafruit_adafruit_as7343_14_channel_light_color_sensor_pcb_adafruit_as7343_14_channel_light_color_sensor_breakout_current/README.md#inside-the-board)

Source · adafruit · a2f44d · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_as7343_14_channel_light_color_sensor_pcb_adafruit_as7343_14_channel_light_color_sensor_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0129/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0198/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0038/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) | U1 · AP7312-3.3/1.8<br>Input bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap7312/example/example_0005/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/as7343/README.md) | X1 · AS7343 | [B5](../../../functional_block_sensor_optical_as7343/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B6](../../../functional_block_analog_rail_bias/example/example_0457/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0458/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B8](../../../functional_block_configuration_strap/example/example_0253/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | EAHC2835WD6 · GREEN | [B9](../../../functional_block_indicator_status/example/example_0172/README.md), [B10](../../../functional_block_indicator_status/example/example_0173/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 0.1uF | [B11](../../../functional_block_power_supply_bypass/example/example_0575/README.md) |
<!-- pattern-examples:end -->
