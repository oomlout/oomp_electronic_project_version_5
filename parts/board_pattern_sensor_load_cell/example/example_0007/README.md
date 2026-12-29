<!-- pattern-examples:start -->
# HX711 Load Cell · example_0007

[board_pattern_sensor_load_cell](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=6af9ea)

[<img src="../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/oomp_normalized/presentation/module_square.svg" width="540" alt="6af9ea modules">](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/README.md#inside-the-board)

Source · soldered_electronics · 6af9ea · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_soldered_electronics_load_cell_ampfilier_hx711_board_hardware_design_sensor_load_cell_hx711_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · breakout

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Converter](../../../../navigation/functional_block/analog/converter/hx711/README.md) | U1 · HX711<br>Local bypass C5 · Local bypass C6 | [B1](../../../functional_block_analog_converter_hx711/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | Q1 · MMBT4403 | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0034/README.md) |
| [RC filter](../../../../navigation/functional_block/power_supply/rc_filter/README.md) | R5 · 10R | [B3](../../../functional_block_power_supply_rc_filter/example/example_0006/README.md) |
| [RC filter](../../../../navigation/functional_block/analog/rc_filter/differential/README.md) | R1 · 100R | [B4](../../../functional_block_analog_rc_filter_differential/example/example_0005/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 pads · 2.54 mm · 5 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_1296/README.md), [B7](../../../functional_block_connector_header/example/example_1311/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | K3 · 4 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_1310/README.md) |
<!-- pattern-examples:end -->
