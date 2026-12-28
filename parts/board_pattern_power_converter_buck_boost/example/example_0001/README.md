<!-- pattern-examples:start -->
# Adafruit Verter TPS63060 2 A Boost Buck · example_0001

[board_pattern_power_converter_buck_boost](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=35dcd4)

[<img src="../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/oomp_normalized/presentation/module_square.svg" width="540" alt="35dcd4 modules">](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/README.md#inside-the-board)

Source · adafruit · 35dcd4 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_verter_pcb_adafruit_verter_tps63060_2_a_boost_buck_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/buck_boost/tps63060/README.md) | U1 · TPS63060<br>Input bypass C1 · Input bypass C2 · Output bypass C5 · Output bypass C6 · Output bypass C7 · Output bypass C8 | [B1](../../../functional_block_power_supply_switching_converter_buck_boost_tps63060/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R1 · 1M | [B2](../../../functional_block_power_supply_feedback_divider/example/example_0002/README.md) |
| [Power good](../../../../navigation/functional_block/indicator/status/power_good/README.md) | Q1 · BSS138 | [B3](../../../functional_block_indicator_status_power_good/example/example_0004/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/data_bias/README.md) | R11 · 75K 1% | [B4](../../../functional_block_communication_usb_data_bias/example/example_0001/README.md) |
| [Mode bias](../../../../navigation/functional_block/configuration/mode_bias/README.md) | R6 · 105K | [B5](../../../functional_block_configuration_mode_bias/example/example_0001/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 7 pads · 2.54 mm | [B6](../../../functional_block_connector_header/example/example_0311/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 2 × TERMBLOCK_1X2 | [B7](../../../functional_block_connector_terminal/example/example_0033/README.md), [B8](../../../functional_block_connector_terminal/example/example_0034/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · USBA_FEMALE | [B9](../../../functional_block_connector_usb/example/example_0034/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R5 · 105K | [B10](../../../functional_block_power_supply_enable/example/example_0005/README.md) |
<!-- pattern-examples:end -->
