<!-- pattern-examples:start -->
# Adafruit DPS310 · example_0020

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=95a7a2)

[<img src="../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/oomp_normalized/presentation/module_square.svg" width="540" alt="95a7a2 modules">](../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/README.md#inside-the-board)

Source · adafruit · 95a7a2 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_dps310_pcb_adafruit_dps310_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0117/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0173/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0073/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0034/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0042/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp280/README.md) | U1 · BMP280_COMBO<br>Local bypass C1 (inferred) | [B6](../../../functional_block_sensor_environmental_bmp280/example/example_0004/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_0542/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0194/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R4 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0017/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R5 · 10K | [B9](../../../functional_block_analog_rail_bias/example/example_0428/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B10](../../../functional_block_configuration_address/example/example_0059/README.md) |
<!-- pattern-examples:end -->
