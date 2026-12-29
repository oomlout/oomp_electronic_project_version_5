<!-- pattern-examples:start -->
# Adafruit MLX90393 Wide Range Magnetometer · example_0005

[board_pattern_sensor_magnetic_field](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8c38e5)

[<img src="../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8c38e5 modules">](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/README.md#inside-the-board)

Source · adafruit · 8c38e5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_wide_range_magnetometer_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B1](../../../functional_block_configuration_resistor_network/example/example_0159/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0160/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q1 · BSS138 | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C1 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0037/README.md) |
| [Magnetic sensor](../../../../navigation/functional_block/sensor/magnetic/mlx90393/README.md) | U1 · MLX90393 | [B5](../../../functional_block_sensor_magnetic_mlx90393/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B6](../../../functional_block_analog_diode/example/example_0174/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B7](../../../functional_block_connector_header/example/example_0697/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0698/README.md) |
<!-- pattern-examples:end -->
