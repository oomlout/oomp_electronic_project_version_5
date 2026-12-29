<!-- pattern-examples:start -->
# Adafruit APDS9999 Proximity Light Color Sensor · example_0005

[board_pattern_sensor_optical_proximity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3f3a63)

[<img src="../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3f3a63 modules">](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/README.md#inside-the-board)

Source · adafruit · 3f3a63 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_apds9999_proximity_light_and_color_sensor_pcb_adafruit_apds9999_proximity_light_color_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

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
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/apds9999/README.md) | U1 · APDS9999<br>Local bypass C1 (inferred) · Local bypass C4 | [B6](../../../functional_block_sensor_optical_apds9999/example/example_0001/README.md), [B8](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R2 · 10K | [B7](../../../functional_block_analog_rail_bias/example/example_0205/README.md) |
<!-- pattern-examples:end -->
