<!-- pattern-examples:start -->
# GPS Shield · example_0027

[board_pattern_gnss](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b7e900)

[<img src="../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b7e900 modules">](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md#inside-the-board)

Source · sparkfun · b7e900 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · shield · uart

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | D2 · BLUE | [B1](../../../functional_block_indicator_activity/example/example_0813/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B2](../../../functional_block_indicator_status_power/example/example_0312/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · APK2112-3.3V<br>Input bypass C1 · Output bypass C2 | [B3](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0131/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 0.1uF | [B4](../../../functional_block_analog_capacitor/example/example_1492/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 100k | [B5](../../../functional_block_configuration_address_bias/example/example_0085/README.md), [B6](../../../functional_block_configuration_address_bias/example/example_0086/README.md) |
| [Coin cell](../../../../navigation/functional_block/battery/coin_cell/README.md) | BAT1 · 12mm | [B7](../../../functional_block_battery_coin_cell/example/example_0034/README.md) |
| [Gps](../../../../navigation/functional_block/communication/gps/README.md) | U2 · GP3906-TLP | [B8](../../../functional_block_communication_gps/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | CS · D_RX + 7 more | [B9](../../../functional_block_configuration_strap/example/example_0904/README.md), [B10](../../../functional_block_configuration_strap/example/example_0905/README.md), [B11](../../../functional_block_configuration_strap/example/example_0906/README.md), [B12](../../../functional_block_configuration_strap/example/example_0907/README.md), [B13](../../../functional_block_configuration_strap/example/example_0908/README.md), [B14](../../../functional_block_configuration_strap/example/example_0909/README.md), [B15](../../../functional_block_configuration_strap/example/example_0910/README.md), [B16](../../../functional_block_configuration_strap/example/example_0911/README.md), [B17](../../../functional_block_configuration_strap/example/example_0912/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | J1 · 38 pads · 2.54 mm | [B18](../../../functional_block_connector_arduino/example/example_0053/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B19](../../../functional_block_connector_header/example/example_2572/README.md), [B20](../../../functional_block_connector_header/example/example_2573/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | 2 × 8 pads · 2.54 mm · 2 pads · 2.54 mm | [B21](../../../functional_block_connector_header/example/example_2574/README.md), [B24](../../../functional_block_connector_header/example/example_2577/README.md), [B25](../../../functional_block_connector_header/example/example_2578/README.md) |
| [Host breakout header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | 8 × 10 pads · 2.54 mm · 6 pads · 2.54 mm | [B22](../../../functional_block_connector_header/example/example_2575/README.md), [B28](../../../functional_block_connector_header/example/example_1811/README.md), [B29](../../../functional_block_connector_header/example/example_1811/README.md), [B31](../../../functional_block_connector_header/example/example_1811/README.md), [B32](../../../functional_block_connector_header/example/example_1811/README.md), [B33](../../../functional_block_connector_header/example/example_1811/README.md), [B34](../../../functional_block_connector_header/example/example_1811/README.md), [B35](../../../functional_block_connector_header/example/example_1811/README.md), [B36](../../../functional_block_connector_header/example/example_1811/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP3 · 7 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_2576/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP1 · 10 pads · 2.54 mm | [B26](../../../functional_block_connector_header/example/example_2579/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/2_54_mm/README.md) | JP10 · 10 pads · 2.54 mm | [B27](../../../functional_block_connector_header/example/example_2580/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP14 · 10 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2581/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | S2 · DPDT | [B37](../../../functional_block_input_switch/example/example_0664/README.md) |
| [Txb0108](../../../../navigation/functional_block/level_translation/integrated/txb0108/README.md) | U3 · TXB0108<br>Local bypass C4 (inferred) | [B38](../../../functional_block_level_translation_integrated_txb0108/example/example_0010/README.md), [B40](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Removable](../../../../navigation/functional_block/memory/removable/README.md) | J2 · USD_CONNECTOR | [B39](../../../functional_block_memory_removable/example/example_0091/README.md) |
| [Reset](../../../../navigation/functional_block/programming/reset/README.md) | S1 · Reset | [B41](../../../functional_block_programming_reset/example/example_0192/README.md) |
<!-- pattern-examples:end -->
