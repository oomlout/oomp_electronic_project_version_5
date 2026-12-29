<!-- pattern-examples:start -->
# Adafruit ENS161 MOX Gas Sensor · example_0010

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b56a90)

[<img src="../../../oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b56a90 modules">](../../../oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/README.md#inside-the-board)

Source · adafruit · b56a90 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ens161_mox_gas_sensor_pcb_adafruit_ens161_mox_gas_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0145/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0224/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0102/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0042/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap7312/README.md) | U1 · AP7312-1833<br>Input bypass C2 | [B5](../../../functional_block_power_supply_linear_regulator_ap7312/example/example_0007/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ens161/README.md) | X1 · ENS161 | [B6](../../../functional_block_sensor_environmental_ens161/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0244/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R4 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0023/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B9](../../../functional_block_analog_rail_bias/example/example_0537/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B10](../../../functional_block_configuration_address/example/example_0095/README.md) |
| [1.8V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0660/README.md) |
<!-- pattern-examples:end -->
