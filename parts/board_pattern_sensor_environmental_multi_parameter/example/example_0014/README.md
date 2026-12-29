<!-- pattern-examples:start -->
# Adafruit BMP280 · example_0014

[board_pattern_sensor_environmental_multi_parameter](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=abac98)

[<img src="../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/oomp_normalized/presentation/module_square.svg" width="540" alt="abac98 modules">](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/README.md#inside-the-board)

Source · adafruit · abac98 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bmp280_breakout_pcb_adafruit_bmp280_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

The project name and silkscreen say BMP280. The owner confirmed BME280 and a footprint ID error, so this example is grouped with multi-parameter sensors.

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 7 pads · 2.54 mm | [B1](../../../functional_block_connector_header_i2c_spi_seven/example/example_0001/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · BSS138 | [B2](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0040/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bme280/README.md) | U1 · BME280 | [B3](../../../functional_block_sensor_environmental_bme280/example/example_0007/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5225/README.md) | U2 · MIC5225-3.3<br>Input bypass C1 · Output bypass C3 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_mic5225/example/example_0001/README.md) |
| [CS and address](../../../../navigation/functional_block/communication/handshake/cs_address/README.md) | D2 · 1N4148 | [B5](../../../functional_block_communication_handshake_cs_address/example/example_0001/README.md) |
<!-- pattern-examples:end -->
