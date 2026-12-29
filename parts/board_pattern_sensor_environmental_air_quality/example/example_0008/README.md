<!-- pattern-examples:start -->
# SGP30 Breakout · example_0008

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8be24d)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8be24d modules">](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/README.md#inside-the-board)

Source · sparkfun · 8be24d · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_air_quality_sensor_sgp30_sgp30_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J2 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0150/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R1 · 10k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0238/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B3](../../../functional_block_indicator_status_power/example/example_0362/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × 220mA/50V/3.5Ω | [B4](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0099/README.md), [B5](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0100/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-1.8V<br>Input bypass C1 · Output bypass C2 | [B6](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0029/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/sgp30/README.md) | U3 · SGP30<br>Local bypass C4 | [B7](../../../functional_block_sensor_environmental_sgp30/example/example_0002/README.md) |
<!-- pattern-examples:end -->
