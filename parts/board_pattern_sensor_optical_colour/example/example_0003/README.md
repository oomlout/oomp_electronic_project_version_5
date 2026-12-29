<!-- pattern-examples:start -->
# Adafruit TCS34725 · example_0003

[board_pattern_sensor_optical_colour](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=7970c5)

[<img src="../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/oomp_normalized/presentation/module_square.svg" width="540" alt="7970c5 modules">](../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/README.md#inside-the-board)

Source · adafruit · 7970c5 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_tcs34725_color_sensor_breakout_pcb_adafruit_tcs34725_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0030/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0031/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/rt9193/README.md) | U2 · RT9193<br>Input bypass C3 · Output bypass C2 | [B3](../../../functional_block_power_supply_linear_regulator_rt9193/example/example_0003/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tcs34725/README.md) | U1 · TCS34725<br>Local bypass C1 (inferred) | [B4](../../../functional_block_sensor_optical_tcs34725/example/example_0001/README.md), [B6](../../../functional_block_power_supply_bypass/example/example_0478/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_0598/README.md) |
| [Illumination](../../../../navigation/functional_block/drive/illumination/mosfet/README.md) | Q3 · BSS138 | [B7](../../../functional_block_drive_illumination_mosfet/example/example_0001/README.md) |
<!-- pattern-examples:end -->
