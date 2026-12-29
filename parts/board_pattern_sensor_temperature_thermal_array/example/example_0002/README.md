<!-- pattern-examples:start -->
# AMG8833 · example_0002

[board_pattern_sensor_temperature_thermal_array](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3e8013)

[<img src="../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3e8013 modules">](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/README.md#inside-the-board)

Source · adafruit · 3e8013 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_amg8833_breakout_pcb_amg8833_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Thermal sensor](../../../../navigation/functional_block/sensor/thermal/infrared_array/amg8833/README.md) | U1 · AMG8833<br>Local bypass C6 | [B1](../../../functional_block_sensor_thermal_infrared_array_amg8833/example/example_0001/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0011/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0012/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · mic5225-3.3<br>Input bypass C5 · Output bypass C4 | [B4](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0008/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · ADDR | [B5](../../../functional_block_configuration_address/example/example_0027/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R5 · 10K | [B6](../../../functional_block_configuration_address_bias/example/example_0008/README.md) |
| [Output pullup](../../../../navigation/functional_block/configuration/output_pullup/README.md) | R1 · 10K | [B7](../../../functional_block_configuration_output_pullup/example/example_0001/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0363/README.md) |
| [Isolated lands header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP2 · 6 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0364/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 10uF | [B10](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
<!-- pattern-examples:end -->
