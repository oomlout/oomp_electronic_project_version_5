<!-- pattern-examples:start -->
# Adafruit BMP388 QT · example_0026

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ebe5b9)

[<img src="../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ebe5b9 modules">](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_qt_current/README.md#inside-the-board)

Source · adafruit · ebe5b9 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bmp3xx_pcb_adafruit_bmp388_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c · spi

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | D2 · 1N4148 | [B1](../../../functional_block_level_translation_diode/example/example_0021/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B2](../../../functional_block_configuration_address/example/example_0126/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B3](../../../functional_block_connector_i2c_stemma_qt/example/example_0088/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R2 · 10K | [B4](../../../functional_block_configuration_resistor_network/example/example_0279/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0072/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B6](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0023/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C4 · Output bypass C5 | [B7](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp388/README.md) | IC1 · BMP388<br>Local bypass C6 (inferred) | [B8](../../../functional_block_sensor_environmental_bmp388/example/example_0002/README.md), [B9](../../../functional_block_power_supply_bypass/example/example_0624/README.md) |
<!-- pattern-examples:end -->
