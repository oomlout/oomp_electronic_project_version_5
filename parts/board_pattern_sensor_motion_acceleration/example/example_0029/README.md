<!-- pattern-examples:start -->
# Adafruit MMA8451 · example_0029

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mma8451_breakout_pcb_adafruit_mma8451_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e23dff)

[<img src="../../../oomp_project_github_adafruit_adafruit_mma8451_breakout_pcb_adafruit_mma8451_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e23dff modules">](../../../oomp_project_github_adafruit_adafruit_mma8451_breakout_pcb_adafruit_mma8451_current/README.md#inside-the-board)

Source · adafruit · e23dff · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mma8451_breakout_pcb_adafruit_mma8451_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0062/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0037/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0015/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/mma8451/README.md) | U1 · MMA8451<br>Local bypass C1 | [B4](../../../functional_block_sensor_motion_mma8451/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B5](../../../functional_block_analog_capacitor/example/example_0510/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R5 · 10K | [B6](../../../functional_block_configuration_address_bias/example/example_0029/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 8 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_1127/README.md) |
<!-- pattern-examples:end -->
