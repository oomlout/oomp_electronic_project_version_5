<!-- pattern-examples:start -->
# LSM303 breakout board · example_0004

[board_pattern_sensor_magnetic_compass](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=94bd53)

[<img src="../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/presentation/module_square.svg" width="540" alt="94bd53 modules">](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md#inside-the-board)

Source · sparkfun · 94bd53 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout · i2c

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Motion sensor](../../../../navigation/functional_block/sensor/motion/lsm303dlh/README.md) | U1 · LSM303DLHSMD<br>Local bypass C1 | [B1](../../../functional_block_sensor_motion_lsm303dlh/example/example_0001/README.md) |
| [Bus channel](../../../../navigation/functional_block/level_translation/mosfet/bus_channel/README.md) | 2 × MOSFET-N-CH | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0101/README.md), [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0102/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U2 · 1.8V<br>Output bypass C5 | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0094/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | U3 · 3.3V<br>Output bypass C2 · Output bypass C6 | [B5](../../../functional_block_power_supply_linear_regulator/example/example_0095/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | 2 × 470pF | [B6](../../../functional_block_analog_capacitor/example/example_1395/README.md), [B7](../../../functional_block_analog_capacitor/example/example_1396/README.md) |
| [Address](../../../../navigation/functional_block/configuration/address/README.md) | SJ1 · SOLDERJUMPER_2WAYPASTE2&amp;3 | [B8](../../../functional_block_configuration_address/example/example_0218/README.md) |
| [I²C header](../../../../navigation/functional_block/connector/i2c/header/2_54_mm/README.md) | JP2 · 4 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_2371/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP5 · 4 pads · 2.54 mm | [B10](../../../functional_block_connector_header/example/example_2372/README.md) |
<!-- pattern-examples:end -->
