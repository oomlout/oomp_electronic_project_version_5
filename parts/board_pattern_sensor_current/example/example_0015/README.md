<!-- pattern-examples:start -->
# SparkFun Power Meter - ACS37800 (Qwiic) · example_0015

[board_pattern_sensor_current](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=a706c6)

[<img src="../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/oomp_normalized/presentation/module_square.svg" width="540" alt="a706c6 modules">](../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/README.md#inside-the-board)

Source · sparkfun_x · a706c6 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_x_qwiic_power_meter_acs37800_qwiic_power_meter_acs37800_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Voltage divider](../../../../navigation/functional_block/analog/voltage_divider/README.md) | RSENSE0 · 8.2k | [B1](../../../functional_block_analog_voltage_divider/example/example_0005/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 4.7k | [B3](../../../functional_block_communication_i2c_pullups/example/example_0115/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0355/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/acs37800/README.md) | U1 · ACS37800<br>Local bypass C1 (inferred) | [B5](../../../functional_block_sensor_current_acs37800/example/example_0001/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_1051/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 4.7k | [B6](../../../functional_block_analog_rail_bias/example/example_2240/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_2241/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NC_TRACE_SILK | [B8](../../../functional_block_configuration_strap/example/example_1201/README.md), [B9](../../../functional_block_configuration_strap/example/example_1202/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | 2 × 1 pads | [B10](../../../functional_block_connector_header/example/example_3052/README.md), [B13](../../../functional_block_connector_header/example/example_3055/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/README.md) | 2 × 1 pads | [B11](../../../functional_block_connector_header/example/example_3053/README.md), [B12](../../../functional_block_connector_header/example/example_3054/README.md) |
<!-- pattern-examples:end -->
