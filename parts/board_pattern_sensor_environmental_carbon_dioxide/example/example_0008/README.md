<!-- pattern-examples:start -->
# Adafruit SCD 41 · example_0008

[board_pattern_sensor_environmental_carbon_dioxide](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b9d961)

[<img src="../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b9d961 modules">](../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/README.md#inside-the-board)

Source · adafruit · b9d961 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_scd_4x_pcb_adafruit_scd_41_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0150/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0225/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C1 · Output bypass C3 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0027/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/scd41/README.md) | X1 · SCD-41 | [B5](../../../functional_block_sensor_environmental_scd41/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 10uF | [B6](../../../functional_block_analog_capacitor/example/example_0430/README.md), [B7](../../../functional_block_analog_capacitor/example/example_0431/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10K | [B8](../../../functional_block_analog_rail_bias/example/example_0548/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPER_2WAY · SOLDERJUMPERCLOSED | [B9](../../../functional_block_configuration_strap/example/example_0312/README.md), [B10](../../../functional_block_configuration_strap/example/example_0313/README.md), [B11](../../../functional_block_configuration_strap/example/example_0314/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D1 · GREEN | [B12](../../../functional_block_indicator_status/example/example_0189/README.md) |
<!-- pattern-examples:end -->
