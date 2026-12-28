<!-- pattern-examples:start -->
# Adafruit Power Boost 1000 Basic · example_0004

[board_pattern_power_converter_boost](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=9ee84d)

[<img src="../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/oomp_normalized/presentation/module_square.svg" width="540" alt="9ee84d modules">](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/README.md#inside-the-board)

Source · adafruit · 9ee84d · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_pcb_adafruit_power_boost_1000_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps61030/README.md) | U1 · TPS61030RSAR<br>Local bypass C1 · Local bypass C4 · Output bypass C2 · Output bypass C3 · Output bypass C6 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61030/example/example_0001/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R3 · 1.87M | [B2](../../../functional_block_power_supply_feedback_divider/example/example_0005/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R1 · 1.87M | [B3](../../../functional_block_battery_voltage_sense/example/example_0005/README.md) |
| [Low battery](../../../../navigation/functional_block/indicator/status/low_battery/README.md) | T1 · MMUN2133LT1G | [B4](../../../functional_block_indicator_status_low_battery/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/data_bias/README.md) | R11 · 75K 1% | [B5](../../../functional_block_communication_usb_data_bias/example/example_0002/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · GREEN | [B6](../../../functional_block_indicator_status_power/example/example_0078/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | B1 · 2 pads · 2 mm | [B7](../../../functional_block_connector_battery/example/example_0023/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_0770/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | 3.5mm · TERMBLOCK_1X2 | [B9](../../../functional_block_connector_terminal/example/example_0091/README.md), [B10](../../../functional_block_connector_terminal/example/example_0092/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | CN1 · USBA_FEMALE | [B11](../../../functional_block_connector_usb/example/example_0113/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R13 · 200K | [B12](../../../functional_block_power_supply_enable/example/example_0010/README.md) |
<!-- pattern-examples:end -->
