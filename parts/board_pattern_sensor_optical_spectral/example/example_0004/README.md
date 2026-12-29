<!-- pattern-examples:start -->
# Adafruit TCS3448 14-Channel Light / Color Sensor Breakout - STEMMA QT / Qwiic · example_0004

[board_pattern_sensor_optical_spectral](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8cf001)

[<img src="../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8cf001 modules">](../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/README.md#inside-the-board)

Source · adafruit · 8cf001 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_tcs3448_14_channel_light_color_sensor_breakout_pcb_adafruit_tcs3448_14_channel_light_color_sensor_breakout_rev_e_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0111/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0164/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0032/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) | U1 · AP7312-3.3/1.8<br>Input bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap7312/example/example_0004/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tcs3448/README.md) | X1 · TCS3448 | [B5](../../../functional_block_sensor_optical_tcs3448/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C1 · 1uF | [B6](../../../functional_block_analog_capacitor/example/example_0322/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 3 × 10K · 22 | [B7](../../../functional_block_analog_rail_bias/example/example_0399/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_0400/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_0401/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_0398/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B11](../../../functional_block_configuration_strap/example/example_0202/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | EAHC2835WD6 · GREEN | [B12](../../../functional_block_indicator_status/example/example_0162/README.md), [B13](../../../functional_block_indicator_status/example/example_0163/README.md) |
<!-- pattern-examples:end -->
