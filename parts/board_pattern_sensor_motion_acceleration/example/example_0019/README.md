<!-- pattern-examples:start -->
# ADXL345 STEMMA QT · example_0019

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6afc22)

[<img src="../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6afc22 modules">](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · 6afc22 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

B1 exposes STEMMA QT and B3 is the accelerometer.

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/accelerometer/adxl343/README.md) | U1 · ADXL343 | [B3](../../../functional_block_sensor_motion_accelerometer_adxl343/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
| [Power light](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0138/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B6](../../../functional_block_connector_header_mode/example/example_0002/README.md) |
<!-- pattern-examples:end -->
