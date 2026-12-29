<!-- pattern-examples:start -->
# BreadBoard-Power-Supply_v10 · example_0008

[board_pattern_power_converter_linear](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=761900)

[<img src="../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/presentation/module_square.svg" width="540" alt="761900 modules">](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/README.md#inside-the-board)

Source · watterott · 761900 · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_breadboard_power_supply_bread_board_power_supply_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Jack and USB selection](../../../../navigation/functional_block/power_supply/input_switch/README.md) | J1 · DC-JACK-2.1 | [B1](../../../functional_block_power_supply_input_switch/example/example_0042/README.md) |
| [5 V regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC1 · VREG-TS1117CW-5V<br>Input bypass C1 · Input bypass C3 · Output bypass C6 · Output bypass C7 | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0150/README.md) |
| [3.3 V regulator](../../../../navigation/functional_block/power_supply/linear_regulator/README.md) | IC2 · VREG-TS1117CW-3V3<br>Input bypass C2 · Input bypass C4 · Output bypass C5 · Output bypass C8 | [B3](../../../functional_block_power_supply_linear_regulator/example/example_0151/README.md) |
| [Rail indication](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · LED-0603 | [B4](../../../functional_block_indicator_status_power/example/example_0392/README.md) |
| [Breadboard rails](../../../../navigation/functional_block/connector/header/power/README.md) | JP1 · 3 pads · 2.54 mm | [B5](../../../functional_block_connector_header_power/example/example_0005/README.md) |
<!-- pattern-examples:end -->
