<!-- pattern-examples:start -->
# Adafruit CCS811 STEMMA QT · example_0006

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_adafruit_ccs811_stemma_qt_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=815252)

[<img src="../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_adafruit_ccs811_stemma_qt_current/oomp_normalized/presentation/module_square.svg" width="540" alt="815252 modules">](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_adafruit_ccs811_stemma_qt_current/README.md#inside-the-board)

Source · adafruit · 815252 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_adafruit_ccs811_stemma_qt_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN3 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0099/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 2 × 10K | [B2](../../../functional_block_configuration_resistor_network/example/example_0142/README.md), [B3](../../../functional_block_configuration_resistor_network/example/example_0172/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q2 · BSS138 | [B4](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0030/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112k/README.md) | U1 · AP2112K-3.3<br>Input bypass C4 · Output bypass C5 (inferred) | [B5](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0043/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ccs811/README.md) | U3 · CCS811<br>Local bypass C6 | [B6](../../../functional_block_sensor_environmental_ccs811/example/example_0002/README.md) |
| [Enable](../../../../navigation/functional_block/configuration/enable/README.md) | SJ2 · SOLDERJUMPERCLOSED | [B7](../../../functional_block_configuration_enable/example/example_0001/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER | [B8](../../../functional_block_configuration_address/example/example_0030/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | D3 · GREEN | [B9](../../../functional_block_indicator_status/example/example_0156/README.md) |
| [Diode](../../../../navigation/functional_block/level_translation/diode/README.md) | 2 × 1N4148 | [B10](../../../functional_block_level_translation_diode/example/example_0009/README.md), [B11](../../../functional_block_level_translation_diode/example/example_0010/README.md) |
<!-- pattern-examples:end -->
