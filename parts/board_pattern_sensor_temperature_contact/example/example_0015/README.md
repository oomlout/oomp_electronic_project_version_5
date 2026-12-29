<!-- pattern-examples:start -->
# Spark Fun Micro Temperature Sensor STTS22 H · example_0015

[board_pattern_sensor_temperature_contact](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_temperature_sensor_stts22_h_spark_fun_micro_temperature_sensor_stts22_h_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ff180b)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_temperature_sensor_stts22_h_spark_fun_micro_temperature_sensor_stts22_h_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ff180b modules">](../../../oomp_project_github_sparkfun_spark_fun_temperature_sensor_stts22_h_spark_fun_micro_temperature_sensor_stts22_h_current/README.md#inside-the-board)

Source · sparkfun · ff180b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_temperature_sensor_stts22_h_spark_fun_micro_temperature_sensor_stts22_h_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0202/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0178/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0374/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/stts22h/README.md) | U2 · STTS22H<br>Local bypass C1 | [B4](../../../functional_block_sensor_environmental_stts22h/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R3 · 10k | [B5](../../../functional_block_analog_rail_bias/example/example_2229/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | R5 · 15K | [B6](../../../functional_block_configuration_address_bias/example/example_0105/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADDR0 · JUMPER-SMT_3_1-NC_TRACE_SILK | [B7](../../../functional_block_configuration_address/example/example_0271/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J3 · 1 pads | [B8](../../../functional_block_connector_header/example/example_3037/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | J4 · 1 pads | [B9](../../../functional_block_connector_header/example/example_1806/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3 | [B10](../../../functional_block_test_contact/example/example_0716/README.md), [B11](../../../functional_block_test_contact/example/example_0715/README.md), [B12](../../../functional_block_test_contact/example/example_0714/README.md), [B13](../../../functional_block_test_contact/example/example_0717/README.md) |
<!-- pattern-examples:end -->
