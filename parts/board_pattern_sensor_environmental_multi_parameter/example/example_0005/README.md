<!-- pattern-examples:start -->
# Spark Fun ENS160 BME280 Breakout · example_0005

[board_pattern_sensor_environmental_multi_parameter](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=91f4a3)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="91f4a3 modules">](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/README.md#inside-the-board)

Source · sparkfun · 91f4a3 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_environmental_combo_breakout_ens160_bme280_qwiic_spark_fun_ens160_bme280_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0124/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R13 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0243/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0281/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U1 · AP2127K-1.8V<br>Input bypass C2 · Output bypass C5 | [B4](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0030/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U3 · BME280<br>Local bypass C1 · Local bypass C6 | [B5](../../../functional_block_sensor_environmental_bme280/example/example_0014/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ens160/README.md) | U2 · ENS160<br>Local bypass C3 (inferred) · Local bypass C4 (inferred) | [B6](../../../functional_block_sensor_environmental_ens160/example/example_0002/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_1223/README.md), [B16](../../../functional_block_power_supply_bypass/example/example_1224/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10k · 100k | [B7](../../../functional_block_configuration_address_bias/example/example_0069/README.md), [B10](../../../functional_block_configuration_address_bias/example/example_0070/README.md), [B11](../../../functional_block_configuration_address_bias/example/example_0071/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10k | [B8](../../../functional_block_analog_rail_bias/example/example_1564/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1643/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JUMPER-SMT_2_NO_SILK · JUMPER-SMT_3_1-NC_TRACE_SILK | [B12](../../../functional_block_configuration_address/example/example_0210/README.md), [B13](../../../functional_block_configuration_address/example/example_0211/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | INT0 · 1 pads | [B14](../../../functional_block_connector_header/example/example_2347/README.md) |
<!-- pattern-examples:end -->
