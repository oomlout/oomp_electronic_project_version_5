<!-- pattern-examples:start -->
# Adafruit HTU21 DF Breakout · example_0018

[board_pattern_sensor_environmental_humidity](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_htu21_d_breakout_pcb_adafruit_htu21_df_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e4254e)

[<img src="../../../oomp_project_github_adafruit_adafruit_htu21_d_breakout_pcb_adafruit_htu21_df_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e4254e modules">](../../../oomp_project_github_adafruit_adafruit_htu21_d_breakout_pcb_adafruit_htu21_df_breakout_current/README.md#inside-the-board)

Source · adafruit · e4254e · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_htu21_d_breakout_pcb_adafruit_htu21_df_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0062/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0037/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 (inferred) | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0019/README.md), [B6](../../../functional_block_power_supply_bypass/example/example_0577/README.md) |
| [Environmental sensor](../../../../navigation/functional_block/sensor/environmental/htu21/README.md) | U1 · HTU21DF<br>Local bypass C1 | [B4](../../../functional_block_sensor_environmental_htu21/example/example_0002/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 5 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_1144/README.md) |
<!-- pattern-examples:end -->
