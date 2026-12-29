<!-- pattern-examples:start -->
# Adafruit BMP085 · example_0009

[board_pattern_sensor_environmental_atmospheric_pressure](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=4db339)

[<img src="../../../oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/oomp_normalized/presentation/module_square.svg" width="540" alt="4db339 modules">](../../../oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/README.md#inside-the-board)

Source · adafruit · 4db339 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_bmp085_pcb_adafruit_bmp085_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0016/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0017/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) | U2 · RT9193-33GB<br>Input bypass C2 · Output bypass C1 | [B3](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0002/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/bmp085/README.md) | U1 · BMP085 | [B4](../../../functional_block_sensor_environmental_bmp085/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | D1 · 1N4148 | [B5](../../../functional_block_analog_diode/example/example_0099/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 7 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_0422/README.md) |
<!-- pattern-examples:end -->
