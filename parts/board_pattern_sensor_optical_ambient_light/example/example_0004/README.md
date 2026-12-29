<!-- pattern-examples:start -->
# Adafruit MAX44009 Lux Light Sensor · example_0004

[board_pattern_sensor_optical_ambient_light](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_max44009_lux_light_sensor_pcb_adafruit_max44009_lux_light_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=415090)

[<img src="../../../oomp_project_github_adafruit_adafruit_max44009_lux_light_sensor_pcb_adafruit_max44009_lux_light_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="415090 modules">](../../../oomp_project_github_adafruit_adafruit_max44009_lux_light_sensor_pcb_adafruit_max44009_lux_light_sensor_current/README.md#inside-the-board)

Source · adafruit · 415090 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_max44009_lux_light_sensor_pcb_adafruit_max44009_lux_light_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0048/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0030/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0004/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/max44009/README.md) | U1 · MAX44009EDT+<br>Local bypass C1 | [B6](../../../functional_block_sensor_optical_max44009/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0205/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R4 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0024/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ2 · SOLDERJUMPER | [B9](../../../functional_block_configuration_address/example/example_0030/README.md) |
<!-- pattern-examples:end -->
