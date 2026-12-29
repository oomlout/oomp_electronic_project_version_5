<!-- pattern-examples:start -->
# Adafruit MPR pressure sensor · example_0001

[board_pattern_sensor_environmental_fluid_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=267362)

[<img src="../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="267362 modules">](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/README.md#inside-the-board)

Source · adafruit · 267362 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mprls_pressure_sensor_breakout_pcb_adafruit_mpr_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B1](../../../functional_block_configuration_resistor_network/example/example_0051/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · 2N7002D | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0003/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/mprseriesi2cpressure/README.md) | U$18 · MPR_SERIES_I2C_PRESSURE | [B4](../../../functional_block_sensor_environmental_mprseriesi2cpressure/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 1000pF | [B5](../../../functional_block_analog_capacitor/example/example_0068/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B6](../../../functional_block_analog_diode/example/example_0063/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0194/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R1 · 10K | [B8](../../../functional_block_programming_reset_bias/example/example_0013/README.md) |
<!-- pattern-examples:end -->
