<!-- pattern-examples:start -->
# Spark Fun Qwiic Accelerometer BMA400 · example_0008

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2f360f)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2f360f modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/README.md#inside-the-board)

Source · sparkfun · 2f360f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_accelerometer_bma400_spark_fun_qwiic_accelerometer_bma400_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0085/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R2 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0143/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0271/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/bma400/README.md) | U1 · BMA400<br>Local bypass C1 · Local bypass C2 | [B4](../../../functional_block_sensor_motion_bma400/example/example_0001/README.md) |
| [Address bias](../../../../navigation/functional_block/configuration/address_bias/README.md) | 2 × 10k | [B5](../../../functional_block_configuration_address_bias/example/example_0068/README.md), [B6](../../../functional_block_configuration_address_bias/example/example_0067/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R6 · 10k | [B7](../../../functional_block_analog_resistor/example/example_0628/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | !CS!0 · JUMPER-SMT_2_NC_TRACE_SILK | [B8](../../../functional_block_configuration_strap/example/example_0559/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | ADR0 · JUMPER-SMT_3_1-NC_TRACE_SILK | [B9](../../../functional_block_configuration_address/example/example_0182/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | J4 · 2 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_2438/README.md) |
<!-- pattern-examples:end -->
