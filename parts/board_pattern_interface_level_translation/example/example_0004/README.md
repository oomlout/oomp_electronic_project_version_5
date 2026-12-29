<!-- pattern-examples:start -->
# Single Supply Logic Level Converter · example_0004

[board_pattern_interface_level_translation](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=5c63b8)

[<img src="../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/oomp_normalized/presentation/module_square.svg" width="540" alt="5c63b8 modules">](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/README.md#inside-the-board)

Source · sparkfun · 5c63b8 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_single_supply_logic_level_converter_single_supply_logic_level_converter_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps61200/README.md) | U2 · TPS61200<br>Input bypass C6 · Output bypass C3 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61200/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R5 · 1.8M | [B2](../../../functional_block_power_supply_feedback_divider/example/example_0012/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/adjustable/README.md) | U3 · MIC5205(ADJ)<br>Output bypass C7 | [B3](../../../functional_block_power_supply_linear_regulator_adjustable/example/example_0005/README.md) |
| [Supply LED](../../../../navigation/functional_block/indicator/status/power/README.md) | D1 · RED | [B4](../../../functional_block_indicator_status_power/example/example_0227/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | 4 pads · 2.54 mm · 2 pads · 2.54 mm | [B5](../../../functional_block_connector_header/example/example_1939/README.md), [B10](../../../functional_block_connector_header/example/example_2023/README.md) |
| [Return only header](../../../../navigation/functional_block/connector/ground/header/README.md) | 2 × 1 pads | [B6](../../../functional_block_connector_header/example/example_1940/README.md), [B7](../../../functional_block_connector_header/example/example_1940/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | 2 × 4 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1941/README.md), [B9](../../../functional_block_connector_header/example/example_1942/README.md) |
| [Txb0104](../../../../navigation/functional_block/level_translation/integrated/txb0104/README.md) | U1 · TXB0104<br>Local bypass C1 (inferred) | [B11](../../../functional_block_level_translation_integrated_txb0104/example/example_0003/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_1102/README.md) |
| [5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 0.1uF | [B13](../../../functional_block_power_supply_bypass/example/example_1170/README.md) |
<!-- pattern-examples:end -->
