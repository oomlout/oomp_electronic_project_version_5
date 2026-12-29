<!-- pattern-examples:start -->
# Adafruit FXOS8700 FXAS21002 9 Do F Breakout · example_0022

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ddf756)

[<img src="../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ddf756 modules">](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/README.md#inside-the-board)

Source · adafruit · ddf756 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_fxos8700_fxas21002_9_do_f_breakout_pcb_adafruit_fxos8700_fxas21002_9_do_f_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0004/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U1 · MIC5225-3.3V<br>Input bypass C1 · Output bypass C6 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0030/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/fxas21002/README.md) | U4 · FXAS21002C | [B4](../../../functional_block_sensor_motion_fxas21002/example/example_0001/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/fxos8700/README.md) | U2 · FXOS8700CQ<br>Local bypass C3 | [B5](../../../functional_block_sensor_motion_fxos8700/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 3 × 0.1uF | [B6](../../../functional_block_analog_capacitor/example/example_0499/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0500/README.md), [B8](../../../functional_block_analog_capacitor/example/example_0501/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B9](../../../functional_block_analog_diode/example/example_0272/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B10](../../../functional_block_analog_rail_bias/example/example_0616/README.md), [B11](../../../functional_block_analog_rail_bias/example/example_0617/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q3 · BSS138 | [B12](../../../functional_block_analog_transistor/example/example_0077/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_1116/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_1117/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B15](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
<!-- pattern-examples:end -->
