<!-- pattern-examples:start -->
# Adafruit MLX90640 · example_0001

[board_pattern_sensor_temperature_thermal_array](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=1c73f5)

[<img src="../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/oomp_normalized/presentation/module_square.svg" width="540" alt="1c73f5 modules">](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/README.md#inside-the-board)

Source · adafruit · 1c73f5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mlx90640_pcb_adafruit_mlx90640_ir_thermal_camera_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0028/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0006/README.md) |
| [Thermal sensor](../../../../navigation/functional_block/sensor/thermal/infrared_array/mlx90640/README.md) | IC1 · MLX90640<br>Local bypass C1 | [B3](../../../functional_block_sensor_thermal_infrared_array_mlx90640/example/example_0001/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
| [Power light](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0139/README.md) |
<!-- pattern-examples:end -->
