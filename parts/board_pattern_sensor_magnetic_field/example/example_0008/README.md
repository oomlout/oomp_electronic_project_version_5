<!-- pattern-examples:start -->
# Adafruit MLX90393 QT · example_0008

[board_pattern_sensor_magnetic_field](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=bab5bb)

[<img src="../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="bab5bb modules">](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_qt_current/README.md#inside-the-board)

Source · adafruit · bab5bb · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mlx90393_pcb_adafruit_mlx90393_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0151/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0226/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U3 · AP2112K-3.3<br>Input bypass C3 · Output bypass C4 (inferred) · Output bypass C5 (inferred) | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0043/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0671/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
| [Magnetic sensor](../../../../navigation/functional_block/sensor/magnetic/mlx90393/README.md) | U1 · MLX90393 | [B6](../../../functional_block_sensor_magnetic_mlx90393/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B7](../../../functional_block_analog_diode/example/example_0248/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | 2 × SOLDERJUMPER | [B8](../../../functional_block_configuration_strap/example/example_0315/README.md), [B9](../../../functional_block_configuration_strap/example/example_0316/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP4 · 6 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_0962/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D2 · GREEN | [B11](../../../functional_block_indicator_status/example/example_0153/README.md) |
<!-- pattern-examples:end -->
