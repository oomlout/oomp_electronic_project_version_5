<!-- pattern-examples:start -->
# TSL2561 5V Rev A · example_0005

[board_pattern_sensor_optical_ambient_light](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=581591)

[<img src="../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/oomp_normalized/presentation/module_square.svg" width="540" alt="581591 modules">](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/README.md#inside-the-board)

Source · adafruit · 581591 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_tsl2561_breakout_board_pcb_tsl2561_5v_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × BSS138 | [B1](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0020/README.md), [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0021/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic522533/README.md) | U2 · MIC5225-3.3<br>Input bypass C2 · Output bypass C3 | [B3](../../../functional_block_power_supply_linear_regulator_mic522533/example/example_0003/README.md) |
| [Optical sensor](../../../../navigation/functional_block/sensor/optical/tsl2561/README.md) | U1 · LIGHT_TSL2561 | [B4](../../../functional_block_sensor_optical_tsl2561/example/example_0001/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER_2WAY | [B5](../../../functional_block_configuration_address/example/example_0033/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_0447/README.md) |
<!-- pattern-examples:end -->
