<!-- pattern-examples:start -->
# Qwiic Current Sensor ADE7953 · example_0008

[board_pattern_sensor_current](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ade7953_qwiic_current_sensor_ade7953_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=579fca)

[<img src="../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ade7953_qwiic_current_sensor_ade7953_current/oomp_normalized/presentation/module_square.svg" width="540" alt="579fca modules">](../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ade7953_qwiic_current_sensor_ade7953_current/README.md#inside-the-board)

Source · sparkfun · 579fca · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_spark_fun_qwiic_current_sensor_ade7953_qwiic_current_sensor_ade7953_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST](../../../../navigation/functional_block/connector/i2c/jst/1_mm/README.md) | J1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_qwiic/example/example_0087/README.md) |
| [Pullups · I²C](../../../../navigation/functional_block/communication/i2c/pullups/README.md) | R4 · 2.2k | [B2](../../../functional_block_communication_i2c_pullups/example/example_0186/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · Red | [B3](../../../functional_block_indicator_status_power/example/example_0213/README.md) |
| [Current sensor](../../../../navigation/functional_block/sensor/current/ade7953/README.md) | U1 · ADE7953ACPZ<br>Local bypass C4 (inferred) | [B4](../../../functional_block_sensor_current_ade7953/example/example_0001/README.md), [B25](../../../functional_block_power_supply_bypass/example/example_1093/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 4 × 33pF · 3 × 1.0uF | [B5](../../../functional_block_analog_capacitor/example/example_1063/README.md), [B6](../../../functional_block_analog_capacitor/example/example_1066/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1067/README.md), [B8](../../../functional_block_analog_capacitor/example/example_1068/README.md), [B9](../../../functional_block_analog_capacitor/example/example_1069/README.md), [B10](../../../functional_block_analog_capacitor/example/example_1064/README.md), [B11](../../../functional_block_analog_capacitor/example/example_1065/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R11 · 2.2k | [B12](../../../functional_block_analog_rail_bias/example/example_1268/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | 4 × 1k · 2 × 5.6 | [B13](../../../functional_block_analog_resistor/example/example_0732/README.md), [B14](../../../functional_block_analog_resistor/example/example_0733/README.md), [B15](../../../functional_block_analog_resistor/example/example_0734/README.md), [B16](../../../functional_block_analog_resistor/example/example_0735/README.md), [B17](../../../functional_block_analog_resistor/example/example_0736/README.md), [B18](../../../functional_block_analog_resistor/example/example_0737/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/README.md) | Y1 · 3.579545MHz | [B19](../../../functional_block_clock_crystal/example/example_0109/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | CS · SCLK | [B20](../../../functional_block_configuration_strap/example/example_0666/README.md), [B21](../../../functional_block_configuration_strap/example/example_0667/README.md) |
| [Contact](../../../../navigation/functional_block/connector/contact/README.md) | J5 · 3.5mm TRRS | [B22](../../../functional_block_connector_contact/example/example_0168/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 × 2 pads · 2.54 mm | [B23](../../../functional_block_connector_header/example/example_1885/README.md), [B24](../../../functional_block_connector_header/example/example_1886/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C5 · 1.0uF | [B26](../../../functional_block_power_supply_bypass/example/example_1093/README.md) |
| [Reset bias](../../../../navigation/functional_block/programming/reset_bias/README.md) | R6 · 4.7k | [B27](../../../functional_block_programming_reset_bias/example/example_0112/README.md) |
<!-- pattern-examples:end -->
