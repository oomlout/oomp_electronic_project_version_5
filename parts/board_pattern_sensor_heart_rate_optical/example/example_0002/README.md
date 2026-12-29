<!-- pattern-examples:start -->
# Spark Fun MAX30101 Qwiic · example_0002

[board_pattern_sensor_heart_rate_optical](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=733f16)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/presentation/module_square.svg" width="540" alt="733f16 modules">](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/README.md#inside-the-board)

Source · sparkfun · 733f16 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_photodetector_breakout_max30101_qwiic_spark_fun_max30101_qwiic_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/pam2401/README.md) | U3 · PAM2401<br>Input bypass C2 (inferred) · Input bypass C5 · Output bypass C6 · Output bypass C7 | [B1](../../../functional_block_power_supply_switching_converter_boost_pam2401/example/example_0002/README.md), [B11](../../../functional_block_power_supply_bypass/example/example_1020/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q6 · 20V/0.2A/8MHz/1.2Ω/1Vth | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0057/README.md) |
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_qwiic/example/example_0047/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0208/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) | U1 · 1.8V/100mA<br>Input bypass C1 · Output bypass C3 · Output bypass C4 | [B5](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0005/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/max30101/README.md) | U2 · MAX30101EFD<br>Local bypass C8 | [B6](../../../functional_block_sensor_optical_max30101/example/example_0002/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 4.7k | [B7](../../../functional_block_analog_resistor/example/example_0844/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | JP2 · INT | [B8](../../../functional_block_configuration_strap/example/example_0738/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/README.md) | J2 · 1 pads | [B9](../../../functional_block_connector_header/example/example_2080/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J4 · 1 pads | [B10](../../../functional_block_connector_header/example/example_2484/README.md) |
<!-- pattern-examples:end -->
