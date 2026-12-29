<!-- pattern-examples:start -->
# MAX30105 Breakout · example_0050

[board_pattern_sensor_optical](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7adc1c)

[<img src="../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7adc1c modules">](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/README.md#inside-the-board)

Source · sparkfun · 7adc1c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7K | [B1](../../../functional_block_communication_i2c_pullups/example/example_0221/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 200mA/50V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0093/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0094/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) | U1 · 1.8V/100mA<br>Input bypass C1 · Input bypass C5 · Output bypass C3 · Output bypass C4 | [B4](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0006/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/max30105/README.md) | U2 · MAX30105 | [B5](../../../functional_block_sensor_optical_max30105/example/example_0001/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 4.7K | [B6](../../../functional_block_analog_resistor/example/example_0872/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP2 · INT | [B7](../../../functional_block_configuration_strap/example/example_0761/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J2 · 5 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_2157/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · 1.8V Test | [B9](../../../functional_block_test_contact/example/example_0781/README.md) |
<!-- pattern-examples:end -->
