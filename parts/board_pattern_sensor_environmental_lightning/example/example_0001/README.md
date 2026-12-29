<!-- pattern-examples:start -->
# Spark Fun AS3935 Lightning Detector · example_0001

[board_pattern_sensor_environmental_lightning](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=b4b9cb)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/oomp_normalized/presentation/module_square.svg" width="540" alt="b4b9cb modules">](../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/README.md#inside-the-board)

Source · sparkfun · b4b9cb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_as3935_lightning_detector_spark_fun_as3935_lightning_detector_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10k | [B1](../../../functional_block_communication_i2c_pullups/example/example_0277/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B2](../../../functional_block_indicator_status_power/example/example_0308/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/as3935/README.md) | U1 · AS3935<br>Local bypass C1 | [B3](../../../functional_block_sensor_environmental_as3935/example/example_0002/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 10uF · 1nF | [B4](../../../functional_block_analog_capacitor/example/example_1479/README.md), [B5](../../../functional_block_analog_capacitor/example/example_1480/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 5 × 10k | [B6](../../../functional_block_analog_rail_bias/example/example_1757/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_1759/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1760/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1761/README.md), [B10](../../../functional_block_analog_rail_bias/example/example_1758/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × JUMPER-SMT_2_NO_SILK · I2C_EN | [B11](../../../functional_block_configuration_strap/example/example_0888/README.md), [B12](../../../functional_block_configuration_strap/example/example_0889/README.md), [B13](../../../functional_block_configuration_strap/example/example_0890/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | J4 · 7 pads · 2.54 mm | [B14](../../../functional_block_connector_header/example/example_2548/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 100uH | [B15](../../../functional_block_power_supply_inductor/example/example_0074/README.md) |
<!-- pattern-examples:end -->
