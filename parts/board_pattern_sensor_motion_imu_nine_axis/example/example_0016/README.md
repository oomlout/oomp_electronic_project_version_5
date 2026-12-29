<!-- pattern-examples:start -->
# Adafruit ICM20948 · example_0016

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bc601f)

[<img src="../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bc601f modules">](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/README.md#inside-the-board)

Source · adafruit · bc601f · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_icm20948_pcb_adafruit_icm20948_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0153/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 4.7K · 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0234/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0235/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0106/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0043/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522518/README.md) | U1 · MIC5225-1.8V<br>Input bypass C5 · Output bypass C6 · Output bypass C7 (inferred) | [B6](../../../functional_block_power_supply_linear_regulator_mic522518/example/example_0001/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0678/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/mpu9250/README.md) | U$21 · MPU-9250_ICM20948 | [B7](../../../functional_block_sensor_motion_mpu9250/example/example_0001/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 0.1uF | [B8](../../../functional_block_analog_capacitor/example/example_0438/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D2 · 1n4148 | [B9](../../../functional_block_analog_diode/example/example_0249/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | R1 · 10K | [B10](../../../functional_block_analog_rail_bias/example/example_0552/README.md) |
| [Transistor](../../../../navigation/functional_block/analog/transistor/README.md) | Q2 · BSS138 | [B11](../../../functional_block_analog_transistor/example/example_0070/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B12](../../../functional_block_configuration_address/example/example_0099/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 6 pads · 2.54 mm | [B13](../../../functional_block_connector_header/example/example_0965/README.md) |
<!-- pattern-examples:end -->
