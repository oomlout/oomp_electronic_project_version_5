<!-- pattern-examples:start -->
# Photon Battery Shield · example_0002

[board_pattern_power_battery](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=3523b4)

[<img src="../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="3523b4 modules">](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/README.md#inside-the-board)

Source · sparkfun · 3523b4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_photon_battery_shield_photon_battery_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c · shield

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831<br>Local bypass C3 (inferred) | [B1](../../../functional_block_battery_charger_mcp73831/example/example_0042/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_1017/README.md) |
| [Diode or](../../../../navigation/functional_block/power_supply/diode_or/README.md) | D1 · MBRA140 | [B2](../../../functional_block_power_supply_diode_or/example/example_0029/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R5 · 10K | [B3](../../../functional_block_communication_i2c_pullups/example/example_0149/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · RED | [B4](../../../functional_block_indicator_activity/example/example_0468/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 1K | [B5](../../../functional_block_analog_rail_bias/example/example_1089/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_1090/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/README.md) | U1 · MAX1704X<br>Local bypass C2 (inferred) | [B7](../../../functional_block_battery_fuel_gauge/example/example_0015/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_1148/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · alert | [B8](../../../functional_block_configuration_strap/example/example_0576/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | JP1 · 5.5x2.1mm Barrel | [B9](../../../functional_block_connector_contact/example/example_0130/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | JP2 · 2 pads · 2 mm | [B10](../../../functional_block_connector_contact/example/example_0131/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/README.md) | JP3 · 48 pads | [B11](../../../functional_block_connector_host_photon/example/example_0002/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C1 · 4.7uF | [B13](../../../functional_block_power_supply_bypass/example/example_1016/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | TP1 · TEST-POINT3X5 | [B15](../../../functional_block_test_contact/example/example_0648/README.md) |
<!-- pattern-examples:end -->
