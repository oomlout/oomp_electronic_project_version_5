<!-- pattern-examples:start -->
# Adafruit VCNL4020 Proximity and Light Sensor · example_0012

[board_pattern_sensor_optical_proximity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e418fa)

[<img src="../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e418fa modules">](../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/README.md#inside-the-board)

Source · adafruit · e418fa · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_vcnl4020_proximity_and_light_sensor_pcb_adafruit_vcnl4020_proximity_and_light_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 4.7K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0277/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0004/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/vcnl4020/README.md) | U1 · VCNL4020-GS08<br>Local bypass C1 (inferred) | [B4](../../../functional_block_sensor_optical_vcnl4020/example/example_0001/README.md), [B8](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_CLOSED | [B5](../../../functional_block_configuration_strap/example/example_0366/README.md) |
| [Header](../../../../navigation/functional_block/connector/unclassified/header/README.md) | JP2 · 1 pads | [B6](../../../functional_block_connector_header/example/example_1143/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B7](../../../functional_block_indicator_status/example/example_0345/README.md) |
<!-- pattern-examples:end -->
