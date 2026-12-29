<!-- pattern-examples:start -->
# Adafruit SPA06 003 Temperature + Pressure Sensor · example_0029

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_spa06_003_temperature_and_pressure_sensor_pcb_adafruit_spa06_003_temperature_pressure_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=fa909c)

[<img src="../../../oomp_project_github_adafruit_adafruit_spa06_003_temperature_and_pressure_sensor_pcb_adafruit_spa06_003_temperature_pressure_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="fa909c modules">](../../../oomp_project_github_adafruit_adafruit_spa06_003_temperature_and_pressure_sensor_pcb_adafruit_spa06_003_temperature_pressure_sensor_current/README.md#inside-the-board)

Source · adafruit · fa909c · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_spa06_003_temperature_and_pressure_sensor_pcb_adafruit_spa06_003_temperature_pressure_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0203/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0301/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0135/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0051/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0027/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/spa06003/README.md) | U1 · SPA06-003<br>Local bypass C1 (inferred) | [B6](../../../functional_block_sensor_environmental_spa06003/example/example_0001/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0799/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0294/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R4 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0033/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B9](../../../functional_block_analog_rail_bias/example/example_0709/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B10](../../../functional_block_configuration_address/example/example_0130/README.md) |
<!-- pattern-examples:end -->
