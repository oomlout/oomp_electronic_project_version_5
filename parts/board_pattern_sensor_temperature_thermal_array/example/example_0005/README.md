<!-- pattern-examples:start -->
# Adafruit AMG8833 · example_0005

[board_pattern_sensor_temperature_thermal_array](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=af069c)

[<img src="../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_current/oomp_normalized/presentation/module_square.svg" width="540" alt="af069c modules">](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_current/README.md#inside-the-board)

Source · adafruit · af069c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_adafruit_amg8833_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Thermal sensor](../../../../navigation/functional_block/sensor/thermal/infrared_array/amg8833/README.md) | U1 · AMG8833<br>Local bypass C6 | [B1](../../../functional_block_sensor_thermal_infrared_array_amg8833/example/example_0002/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0148/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R8 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C7 · Output bypass C8 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · ADDR | [B7](../../../functional_block_configuration_address/example/example_0085/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R5 · 10K | [B8](../../../functional_block_configuration_address_bias/example/example_0019/README.md) |
| [Output pullup](../../../../navigation/functional_block/configuration/output_pullup/README.md) | R1 · 10K | [B9](../../../functional_block_configuration_output_pullup/example/example_0004/README.md) |
| [Isolated lands header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0364/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B11](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
<!-- pattern-examples:end -->
