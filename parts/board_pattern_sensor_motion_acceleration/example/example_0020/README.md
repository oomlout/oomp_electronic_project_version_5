<!-- pattern-examples:start -->
# Adafruit MSA301 · example_0020

[board_pattern_sensor_motion_acceleration](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_msa301_pcb_adafruit_msa301_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=79e111)

[<img src="../../../oomp_project_github_adafruit_adafruit_msa301_pcb_adafruit_msa301_current/oomp_normalized/presentation/module_square.svg" width="540" alt="79e111 modules">](../../../oomp_project_github_adafruit_adafruit_msa301_pcb_adafruit_msa301_current/README.md#inside-the-board)

Source · adafruit · 79e111 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_msa301_pcb_adafruit_msa301_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/msa301/README.md) | IC1 · MSA301<br>Local bypass C1 | [B1](../../../functional_block_sensor_motion_msa301/example/example_0003/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0139/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R3 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · GREEN | [B4](../../../functional_block_indicator_status_power/example/example_0058/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B5](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U2 · AP2112K-3.3<br>Input bypass C2 · Output bypass C3 | [B6](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0040/README.md) |
<!-- pattern-examples:end -->
