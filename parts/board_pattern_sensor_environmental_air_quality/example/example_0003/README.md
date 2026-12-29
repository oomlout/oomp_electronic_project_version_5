<!-- pattern-examples:start -->
# CCS811 · example_0003

[board_pattern_sensor_environmental_air_quality](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=2b98c6)

[<img src="../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/oomp_normalized/presentation/module_square.svg" width="540" alt="2b98c6 modules">](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/README.md#inside-the-board)

Source · adafruit · 2b98c6 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ccs811_breakout_pcb_ccs811_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | 100k · 10k | [B1](../../../functional_block_configuration_resistor_network/example/example_0059/README.md), [B2](../../../functional_block_configuration_resistor_network/example/example_0060/README.md) |
| [I²C level shift](../../../../navigation/functional_block/level_translation/mosfet/dual_i2c/README.md) | Q3 · 2N7002D | [B3](../../../functional_block_level_translation_mosfet_dual_i2c/example/example_0010/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 (inferred) | [B4](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0005/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/ccs811/README.md) | U3 · CCS811<br>Local bypass C1 | [B5](../../../functional_block_sensor_environmental_ccs811/example/example_0001/README.md) |
| [Diode](../../../../navigation/functional_block/analog/diode/README.md) | 2 × 1N4148 | [B6](../../../functional_block_analog_diode/example/example_0070/README.md), [B7](../../../functional_block_analog_diode/example/example_0071/README.md) |
| [Resistor](../../../../navigation/functional_block/analog/resistor/README.md) | R5 · 10K NTC | [B8](../../../functional_block_analog_resistor/example/example_0104/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP3 · 8 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0227/README.md) |
<!-- pattern-examples:end -->
