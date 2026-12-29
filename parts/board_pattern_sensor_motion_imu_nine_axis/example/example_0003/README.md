<!-- pattern-examples:start -->
# Adafruit LIS3MDL + LSM6DS33 · example_0003

[board_pattern_sensor_motion_imu_nine_axis](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=12d373)

[<img src="../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/oomp_normalized/presentation/module_square.svg" width="540" alt="12d373 modules">](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md#inside-the-board)

Source · adafruit · 12d373 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0205/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/magnetometer/lis3mdl/README.md) | IC1 · LIS3MDL<br>Local bypass C5 | [B3](../../../functional_block_sensor_motion_magnetometer_lis3mdl/example/example_0001/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B4](../../../functional_block_connector_header_mode/example/example_0001/README.md) |
| [Power light](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0008/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C1 · Output bypass C3 | [B6](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0001/README.md) |
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/imu/lsm6ds33/README.md) | IC2 · LSM6DS33 | [B7](../../../functional_block_sensor_motion_imu_lsm6ds33/example/example_0001/README.md) |
| [Address straps](../../../../navigation/functional_block/communication/handshake/dual_address/README.md) | R1 · 10K | [B8](../../../functional_block_communication_handshake_dual_address/example/example_0001/README.md) |
<!-- pattern-examples:end -->
