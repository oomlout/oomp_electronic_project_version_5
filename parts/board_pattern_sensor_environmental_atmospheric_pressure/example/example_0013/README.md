<!-- pattern-examples:start -->
# Spark Fun Pressure Sensor BMP581 Qwiic Micro · example_0013

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6baba4)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6baba4 modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/README.md#inside-the-board)

Source · sparkfun · 6baba4 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_pressure_sensor_bmp581_spark_fun_pressure_sensor_bmp581_qwiic_micro_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0098/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0206/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0248/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp581/README.md) | U1 · BMP581<br>Local bypass C1 | [B4](../../../functional_block_sensor_environmental_bmp581/example/example_0002/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 10K | [B5](../../../functional_block_analog_rail_bias/example/example_1395/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_1396/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | JP1 · ADR | [B7](../../../functional_block_configuration_address/example/example_0194/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J2 · 1 pads | [B8](../../../functional_block_connector_header/example/example_1805/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | J3 · 1 pads | [B9](../../../functional_block_connector_header/example/example_1806/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TEST-POINT3 | [B10](../../../functional_block_test_contact/example/example_0717/README.md), [B11](../../../functional_block_test_contact/example/example_0758/README.md), [B12](../../../functional_block_test_contact/example/example_0715/README.md), [B13](../../../functional_block_test_contact/example/example_0716/README.md) |
<!-- pattern-examples:end -->
