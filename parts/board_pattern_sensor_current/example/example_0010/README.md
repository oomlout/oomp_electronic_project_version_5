<!-- pattern-examples:start -->
# Adafruit INA3221 Breakout · example_0010

[board_pattern_sensor_current](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=80cdc7)

[<img src="../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="80cdc7 modules">](../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/README.md#inside-the-board)

Source · adafruit · 80cdc7 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ina3221_breakout_pcb_adafruit_ina3221_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Current sensor](../../../../navigation/functional_block/sensor/current/shunt/README.md) | 3 × 0.05ohm | [B1](../../../functional_block_sensor_current_shunt/example/example_0002/README.md), [B2](../../../functional_block_sensor_current_shunt/example/example_0003/README.md), [B3](../../../functional_block_sensor_current_shunt/example/example_0004/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B4](../../../functional_block_connector_i2c_stemma_qt/example/example_0098/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K pack | [B5](../../../functional_block_configuration_resistor_network/example/example_0140/README.md), [B6](../../../functional_block_configuration_resistor_network/example/example_0141/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/ina3221/README.md) | IC1 · INA3221<br>Local bypass C1 | [B7](../../../functional_block_sensor_current_ina3221/example/example_0001/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPERCLOSED | [B8](../../../functional_block_configuration_strap/example/example_0180/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | A0 · SOLDERJUMPERREFLOW_NOPASTE | [B9](../../../functional_block_configuration_address/example/example_0083/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B10](../../../functional_block_indicator_status/example/example_0155/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
<!-- pattern-examples:end -->
