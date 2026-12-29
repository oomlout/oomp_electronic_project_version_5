<!-- pattern-examples:start -->
# Adafruit BMP280 STEMMA QT · example_0003

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=18cbbd)

[<img src="../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="18cbbd modules">](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · 18cbbd · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0206/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0052/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp280/README.md) | U1 · BMP280_COMBO<br>Local bypass C1 | [B3](../../../functional_block_sensor_environmental_bmp280/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0002/README.md) |
| [Power light](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B5](../../../functional_block_indicator_status_power/example/example_0139/README.md) |
| [CS and address](../../../../navigation/functional_block/communication/handshake/cs_address/README.md) | D2 · 1N4148 | [B6](../../../functional_block_communication_handshake_cs_address/example/example_0002/README.md) |
<!-- pattern-examples:end -->
