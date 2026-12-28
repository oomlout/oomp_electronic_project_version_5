<!-- pattern-examples:start -->
# sparkfun battery babysitter · example_0001

[board_pattern_battery_charger_gauge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=72d352)

[<img src="../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="72d352 modules">](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/README.md#inside-the-board)

Source · sparkfun · 72d352 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Charger](../../../../navigation/functional_block/battery/charger/bq24075/README.md) | U1 · BQ24075 | [B1](../../../functional_block_battery_charger_bq24075/example/example_0001/README.md) |
| [Fuel gauge](../../../../navigation/functional_block/battery/fuel_gauge/bq27441/README.md) | U2 · BQ27441-G1<br>Local bypass C4 | [B2](../../../functional_block_battery_fuel_gauge_bq27441/example/example_0001/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 4.7K | [B3](../../../functional_block_communication_i2c_pullups/example/example_0211/README.md) |
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | S2 · SW_DIP-2_SMD | [B4](../../../functional_block_configuration_mode/example/example_0053/README.md) |
| [Enable](../../../../navigation/functional_block/configuration/enable/README.md) | S1 · RIGHT_ANGLE_SLIDE_SWITCH_SMD | [B5](../../../functional_block_configuration_enable/example/example_0008/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | R1 · TS | [B6](../../../functional_block_battery_temperature_sense/example/example_0009/README.md) |
| [Timer](../../../../navigation/functional_block/battery/timer/README.md) | R3 · TMR | [B7](../../../functional_block_battery_timer/example/example_0001/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | R4 · ISET | [B8](../../../functional_block_battery_charge_program/example/example_0025/README.md) |
| [Input limit](../../../../navigation/functional_block/battery/input_limit/README.md) | R6 · ILIM | [B9](../../../functional_block_battery_input_limit/example/example_0002/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | D1 · BLUE | [B10](../../../functional_block_indicator_status_charge/example/example_0018/README.md) |
| [PGOOD option](../../../../navigation/functional_block/indicator/status/power_good/README.md) | D2 · RED | [B11](../../../functional_block_indicator_status_power_good/example/example_0006/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP10 · 4 pads · 2.54 mm | [B12](../../../functional_block_connector_i2c_header/example/example_0001/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R15 · 10K | [B13](../../../functional_block_analog_rail_bias/example/example_1419/README.md) |
| [Enable bias](../../../../navigation/functional_block/configuration/enable_bias/README.md) | R8 · 100k | [B14](../../../functional_block_configuration_enable_bias/example/example_0009/README.md) |
| [Power · JST](../../../../navigation/functional_block/connector/power/jst/2_mm/README.md) | 2 × 2 pads · 2 mm | [B15](../../../functional_block_connector_battery/example/example_0061/README.md), [B23](../../../functional_block_connector_power/example/example_0022/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | JP12 · 1 pads | [B16](../../../functional_block_connector_header/example/example_2074/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | JP13 · 1 pads | [B17](../../../functional_block_connector_header/example/example_2075/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP11 · 2 pads · 2.54 mm | [B18](../../../functional_block_connector_header/example/example_2076/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 4 × 2 pads · 2.54 mm | [B19](../../../functional_block_connector_header/example/example_2077/README.md), [B20](../../../functional_block_connector_header/example/example_2077/README.md), [B21](../../../functional_block_connector_header/example/example_2078/README.md), [B22](../../../functional_block_connector_header/example/example_2079/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × M023.5MM-NO_SILK | [B24](../../../functional_block_connector_terminal/example/example_0209/README.md), [B25](../../../functional_block_connector_terminal/example/example_0210/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP1 · USB-AB-MICRO-SMD_V03 | [B26](../../../functional_block_connector_usb/example/example_0275/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TEST-POINT3X4 | [B27](../../../functional_block_test_contact/example/example_0764/README.md), [B28](../../../functional_block_test_contact/example/example_0765/README.md) |
<!-- pattern-examples:end -->
