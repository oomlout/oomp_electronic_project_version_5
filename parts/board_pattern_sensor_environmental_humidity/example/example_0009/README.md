<!-- pattern-examples:start -->
# Adafruit Si7021 Original · example_0009

[board_pattern_sensor_environmental_humidity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=8d7372)

[<img src="../../../oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/oomp_normalized/presentation/module_square.svg" width="540" alt="8d7372 modules">](../../../oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/README.md#inside-the-board)

Source · adafruit · 8d7372 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_si7021_pcb_adafruit_si7021_original_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0036/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0037/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U1 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0015/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/si7021/README.md) | U2 · Si7021-A20<br>Local bypass C1 | [B4](../../../functional_block_sensor_environmental_si7021/example/example_0002/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 5 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_0701/README.md) |
<!-- pattern-examples:end -->
