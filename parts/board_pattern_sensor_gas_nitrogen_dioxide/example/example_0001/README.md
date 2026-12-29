<!-- pattern-examples:start -->
# SparkFun Nitrogen Dioxide Gas Sensor - GM-102B (Qwiic) · example_0001

[board_pattern_sensor_gas_nitrogen_dioxide](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=37de09)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/oomp_normalized/presentation/module_square.svg" width="540" alt="37de09 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/README.md#inside-the-board)

Source · sparkfun · 37de09 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_gas_sensors_gm_x02_b_spark_fun_qwiic_gas_sensor_gm_102_b_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0091/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0242/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B3](../../../functional_block_indicator_status_power/example/example_0213/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9080/README.md) | IC2 · RT9080N-08GJ5<br>Input bypass C3 (inferred) | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0015/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_1075/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/gm102b/README.md) | U1 · GM-102B | [B5](../../../functional_block_sensor_environmental_gm102b/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 0.1uF · 1.0uF | [B6](../../../functional_block_analog_capacitor/example/example_1109/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1111/README.md) |
| [Converter](../../../../navigation/functional_block/analog/converter/README.md) | IC3 · ADC101C021 | [B8](../../../functional_block_analog_converter/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 10k · 68.1k | [B9](../../../functional_block_analog_rail_bias/example/example_1313/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1099/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R1 · 15k | [B11](../../../functional_block_analog_resistor/example/example_0648/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADR0 · ADR1 | [B12](../../../functional_block_configuration_address/example/example_0217/README.md), [B13](../../../functional_block_configuration_address/example/example_0189/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 0.1uF | [B14](../../../functional_block_power_supply_bypass/example/example_1074/README.md) |
<!-- pattern-examples:end -->
