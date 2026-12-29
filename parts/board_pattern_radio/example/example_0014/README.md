<!-- pattern-examples:start -->
# electric imp shield · example_0014

[board_pattern_radio](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ba2ca5)

[<img src="../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ba2ca5 modules">](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/README.md#inside-the-board)

Source · sparkfun · ba2ca5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_electric_imp_shield_electric_imp_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_bus_channel/example/example_0012/README.md), [B2](../../../functional_block_level_translation_bus_channel/example/example_0013/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED3 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0314/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | RED · YELLOW | [B4](../../../functional_block_indicator_activity/example/example_0817/README.md), [B5](../../../functional_block_indicator_activity/example/example_0818/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) | U3 · MIC5219-3.3<br>Input bypass C3 · Output bypass C5 | [B6](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0009/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 100k | [B7](../../../functional_block_analog_rail_bias/example/example_1792/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPER_2WAYS | [B8](../../../functional_block_configuration_strap/example/example_0918/README.md), [B9](../../../functional_block_configuration_strap/example/example_0919/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ3 · cd | [B10](../../../functional_block_configuration_address/example/example_0237/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U2 · 28 pads · 2.54 mm | [B11](../../../functional_block_connector_arduino/example/example_0054/README.md) |
| [Electric imp](../../../../navigation/functional_block/connector/electric_imp/README.md) | U1 · ELECTRIC_IMP | [B12](../../../functional_block_connector_electric_imp/example/example_0002/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 2 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_2588/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2589/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP5 · 6 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_2590/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B16](../../../functional_block_connector_header/example/example_2591/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 8 pads · 2.54 mm · 9 pads · 2.54 mm + 1 more | [B17](../../../functional_block_connector_header/example/example_2592/README.md), [B18](../../../functional_block_connector_header/example/example_2593/README.md), [B19](../../../functional_block_connector_header/example/example_2594/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 1.0uF | [B21](../../../functional_block_power_supply_bypass/example/example_1148/README.md) |
| [Authentication](../../../../navigation/functional_block/security/authentication/atsha204/README.md) | U4 · ATSHA204-TSU<br>Local bypass C4 (inferred) | [B22](../../../functional_block_security_authentication_atsha204/example/example_0002/README.md), [B20](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
<!-- pattern-examples:end -->
