<!-- pattern-examples:start -->
# CSS811 CO2 TVOC Breakout · example_0001

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ccs811_air_quality_breakout_css811_co2_tvoc_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=14f250)

[<img src="../../../oomp_project_github_sparkfun_ccs811_air_quality_breakout_css811_co2_tvoc_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="14f250 modules">](../../../oomp_project_github_sparkfun_ccs811_air_quality_breakout_css811_co2_tvoc_breakout_current/README.md#inside-the-board)

Source · sparkfun · 14f250 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ccs811_air_quality_breakout_css811_co2_tvoc_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 4.7k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0115/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ccs811/README.md) | U2 · CCS811<br>Local bypass C2 | [B2](../../../functional_block_sensor_environmental_ccs811/example/example_0005/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 10k + 1 more | [B3](../../../functional_block_analog_rail_bias/example/example_0930/README.md), [B5](../../../functional_block_analog_rail_bias/example/example_0931/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0932/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R6 · 100k | [B4](../../../functional_block_configuration_address_bias/example/example_0043/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R12 · 10k | [B7](../../../functional_block_analog_resistor/example/example_0552/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP2 · JUMPER-SMT_2_NO_SILK | [B8](../../../functional_block_configuration_address/example/example_0145/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J2 · 3 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1453/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | J8 · 4 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_1454/README.md) |
<!-- pattern-examples:end -->
