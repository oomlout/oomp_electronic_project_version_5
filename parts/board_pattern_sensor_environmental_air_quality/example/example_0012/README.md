<!-- pattern-examples:start -->
# Spark Fun Air Quality ENS160 · example_0012

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d8e676)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d8e676 modules">](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/README.md#inside-the-board)

Source · sparkfun · d8e676 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_indoor_air_quality_sensor_ens160_spark_fun_air_quality_ens160_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0171/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0313/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0355/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U1 · AP2127K-1.8V<br>Input bypass C1 · Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0034/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ens160/README.md) | U2 · ENS-160<br>Local bypass C3 · Local bypass C4 | [B5](../../../functional_block_sensor_environmental_ens160/example/example_0003/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B6](../../../functional_block_analog_rail_bias/example/example_1917/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_2082/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10k | [B8](../../../functional_block_configuration_address_bias/example/example_0091/README.md), [B9](../../../functional_block_configuration_address_bias/example/example_0090/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADDR0 · JUMPER-SMT_3_1-NC_TRACE_SILK | [B10](../../../functional_block_configuration_address/example/example_0247/README.md) |
<!-- pattern-examples:end -->
