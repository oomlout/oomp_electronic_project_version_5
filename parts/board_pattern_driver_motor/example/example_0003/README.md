<!-- pattern-examples:start -->
# Spark Fun Ardumoto · example_0003

[board_pattern_driver_motor](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6efdcc)

[<img src="../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6efdcc modules">](../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/README.md#inside-the-board)

Source · sparkfun · 6efdcc · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ardumoto_motor_driver_shield_spark_fun_ardumoto_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Inverter](../../../../navigation/functional_block/logic/inverter/README.md) | 2 × 74HC1G04 | [B1](../../../functional_block_logic_inverter/example/example_0007/README.md), [B2](../../../functional_block_logic_inverter/example/example_0008/README.md) |
| [Flyback](../../../../navigation/functional_block/protection/flyback/README.md) | 4 × 1A/40V/500mV | [B3](../../../functional_block_protection_flyback/example/example_0001/README.md), [B4](../../../functional_block_protection_flyback/example/example_0002/README.md), [B5](../../../functional_block_protection_flyback/example/example_0003/README.md), [B6](../../../functional_block_protection_flyback/example/example_0004/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 4 × RED · 2 × BLUE + 1 more | [B7](../../../functional_block_indicator_activity/example/example_0599/README.md), [B8](../../../functional_block_indicator_activity/example/example_0605/README.md), [B9](../../../functional_block_indicator_activity/example/example_0606/README.md), [B10](../../../functional_block_indicator_activity/example/example_0600/README.md), [B11](../../../functional_block_indicator_activity/example/example_0601/README.md), [B12](../../../functional_block_indicator_activity/example/example_0602/README.md), [B13](../../../functional_block_indicator_activity/example/example_0603/README.md), [B14](../../../functional_block_indicator_activity/example/example_0604/README.md) |
| [Motor](../../../../navigation/functional_block/drive/motor/l298/README.md) | U2 · L298 | [B15](../../../functional_block_drive_motor_l298/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 0.1uF | [B16](../../../functional_block_analog_capacitor/example/example_0968/README.md), [B17](../../../functional_block_analog_capacitor/example/example_0968/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 5 × 31NCT | [B18](../../../functional_block_configuration_strap/example/example_0730/README.md), [B19](../../../functional_block_configuration_strap/example/example_0731/README.md), [B20](../../../functional_block_configuration_strap/example/example_0732/README.md), [B21](../../../functional_block_configuration_strap/example/example_0733/README.md), [B22](../../../functional_block_configuration_strap/example/example_0734/README.md) |
| [Arduino shield](../../../../navigation/functional_block/connector/arduino_shield/header/2_54_mm/multi_bank/README.md) | U1 · 32 pads · 2.54 mm | [B23](../../../functional_block_connector_arduino/example/example_0043/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 6 × 1 pads | [B24](../../../functional_block_connector_header/example/example_2048/README.md), [B25](../../../functional_block_connector_header/example/example_2049/README.md), [B26](../../../functional_block_connector_header/example/example_2050/README.md), [B27](../../../functional_block_connector_header/example/example_2051/README.md), [B28](../../../functional_block_connector_header/example/example_2052/README.md), [B29](../../../functional_block_connector_header/example/example_2053/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | J9 · 2 pads · 2.54 mm | [B30](../../../functional_block_connector_header/example/example_2054/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 3 × 2 pads · 2.54 mm · 6 pads · 2.54 mm | [B31](../../../functional_block_connector_header/example/example_2055/README.md), [B32](../../../functional_block_connector_header/example/example_2056/README.md), [B33](../../../functional_block_connector_header/example/example_2057/README.md), [B35](../../../functional_block_connector_header/example/example_2059/README.md) |
| [Motor outputs header](../../../../navigation/functional_block/connector/unclassified/header/2_54_mm/README.md) | J8 · 4 pads · 2.54 mm | [B34](../../../functional_block_connector_header/example/example_2058/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | 6 pads · 2.54 mm · 8 pads · 2.54 mm | [B36](../../../functional_block_connector_header/example/example_2060/README.md), [B38](../../../functional_block_connector_header/example/example_2062/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J4 · 7 pads · 2.54 mm | [B37](../../../functional_block_connector_header/example/example_2061/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | CONN_023.5MM · CONN_04SCREW | [B39](../../../functional_block_connector_terminal/example/example_0207/README.md), [B40](../../../functional_block_connector_terminal/example/example_0208/README.md) |
| [VIN rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 100uF | [B41](../../../functional_block_power_supply_bypass/example/example_1143/README.md) |
<!-- pattern-examples:end -->
