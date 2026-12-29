<!-- pattern-examples:start -->
# Spark Fun Pulse Oximeter Heart Rate Sensor · example_0001

[board_pattern_sensor_heart_rate_optical](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=381743)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/oomp_normalized/presentation/module_square.svg" width="540" alt="381743 modules">](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/README.md#inside-the-board)

Source · sparkfun · 381743 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_pulse_oximeter_heart_rate_sensor_spark_fun_pulse_oximeter_heart_rate_sensor_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0055/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | 2 × 4.7k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0152/README.md), [B3](../../../functional_block_communication_i2c_pullups/example/example_0153/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/sp6214/README.md) | U3 · 1.8V/100mA<br>Output bypass C5 | [B4](../../../functional_block_power_supply_linear_regulator_sp6214/example/example_0002/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/max30101/README.md) | U1 · MAX30101EFD<br>Local bypass C2 | [B5](../../../functional_block_sensor_optical_max30101/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C7 · 1.0uF | [B6](../../../functional_block_analog_capacitor/example/example_0943/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 100k · 4.7k + 1 more | [B7](../../../functional_block_analog_rail_bias/example/example_1100/README.md), [B8](../../../functional_block_analog_rail_bias/example/example_1101/README.md), [B9](../../../functional_block_analog_rail_bias/example/example_1102/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 32.768kHz | [B10](../../../functional_block_clock_crystal/example/example_0097/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/README.md) | J4 · 1 pads | [B11](../../../functional_block_connector_header/example/example_1649/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C3 · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_1021/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 22uF | [B14](../../../functional_block_power_supply_bypass/example/example_1022/README.md) |
| [Inductor](../../../../navigation/functional_block/power_supply/inductor/README.md) | L1 · 2.2μH | [B15](../../../functional_block_power_supply_inductor/example/example_0048/README.md) |
| [Device](../../../../navigation/functional_block/unresolved/device/README.md) | MAX32664GWEA · PAM2401<br>Local bypass C6 (inferred) | [B16](../../../functional_block_unresolved_device/example/example_0124/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_1019/README.md), [B17](../../../functional_block_unresolved_device/example/example_0125/README.md) |
<!-- pattern-examples:end -->
