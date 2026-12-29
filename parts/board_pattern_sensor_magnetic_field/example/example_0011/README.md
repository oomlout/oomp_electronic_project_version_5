<!-- pattern-examples:start -->
# Adafruit QMC5883 P Magnetometer · example_0011

[board_pattern_sensor_magnetic_field](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_qmc5883_p_triple_axis_magnetometer_pcb_adafruit_qmc5883_p_magnetometer_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d63727)

[<img src="../../../oomp_project_github_adafruit_adafruit_qmc5883_p_triple_axis_magnetometer_pcb_adafruit_qmc5883_p_magnetometer_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d63727 modules">](../../../oomp_project_github_adafruit_adafruit_qmc5883_p_triple_axis_magnetometer_pcb_adafruit_qmc5883_p_magnetometer_current/README.md#inside-the-board)

Source · adafruit · d63727 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_qmc5883_p_triple_axis_magnetometer_pcb_adafruit_qmc5883_p_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0176/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K Pack | [B2](../../../functional_block_configuration_resistor_network/example/example_0264/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0119/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0046/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2127/README.md) | U2 · AP2127K-3.3<br>Input bypass C2 · Output bypass C3 | [B5](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0022/README.md) |
| [Magnetic sensor](../../../../navigation/functional_block/sensor/magnetic/qmc5883/README.md) | U1 · QMC5883P<br>Local bypass C1 | [B6](../../../functional_block_sensor_magnetic_qmc5883/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 10uF | [B7](../../../functional_block_analog_capacitor/example/example_0481/README.md) |
<!-- pattern-examples:end -->
