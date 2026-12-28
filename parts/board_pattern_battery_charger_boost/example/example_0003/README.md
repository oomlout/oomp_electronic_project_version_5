<!-- pattern-examples:start -->
# Adafruit Power Boost 1000 C · example_0003

[board_pattern_battery_charger_boost](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=c4fbf5)

[<img src="../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="c4fbf5 modules">](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/README.md#inside-the-board)

Source · adafruit · c4fbf5 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_power_boost_1000_c_adafruit_power_boost_1000_c_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps61090/README.md) | U1 · TPS61090RSAR<br>Local bypass C1 · Local bypass C4 · Output bypass C2 · Output bypass C6 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0003/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R3 · 1.87M | [B2](../../../functional_block_power_supply_feedback_divider/example/example_0008/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R1 · 1.87M | [B3](../../../functional_block_battery_voltage_sense/example/example_0008/README.md) |
| [Low battery](../../../../navigation/functional_block/indicator/status/low_battery/README.md) | T1 · MMUN2133LT1G | [B4](../../../functional_block_indicator_status_low_battery/example/example_0004/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/data_bias/README.md) | R11 · 75K 1% | [B5](../../../functional_block_communication_usb_data_bias/example/example_0005/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73871/README.md) | U2 · MCP73871 | [B6](../../../functional_block_battery_charger_mcp73871/example/example_0002/README.md) |
| [Input sense](../../../../navigation/functional_block/battery/input_sense/README.md) | R6 · 270K | [B7](../../../functional_block_battery_input_sense/example/example_0002/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | ORANGE · GREEN | [B8](../../../functional_block_indicator_status_charge/example/example_0013/README.md), [B9](../../../functional_block_indicator_status_charge/example/example_0014/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED2 · BLUE | [B10](../../../functional_block_indicator_status_power/example/example_0116/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | 1.0K · 100K | [B11](../../../functional_block_battery_charge_program/example/example_0017/README.md), [B12](../../../functional_block_battery_charge_program/example/example_0018/README.md) |
| [Temperature sense](../../../../navigation/functional_block/battery/temperature_sense/README.md) | THERM0 · 15K | [B13](../../../functional_block_battery_temperature_sense/example/example_0007/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | B1 · 2 pads · 2 mm | [B14](../../../functional_block_connector_battery/example/example_0033/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP2 · 8 pads · 2.54 mm | [B15](../../../functional_block_connector_header/example/example_1025/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | X1 · TERMBLOCK_1X2 | [B16](../../../functional_block_connector_terminal/example/example_0128/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | MicroUSB · USBA_FEMALE | [B17](../../../functional_block_connector_usb/example/example_0146/README.md), [B18](../../../functional_block_connector_usb/example/example_0147/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R13 · 200K | [B19](../../../functional_block_power_supply_enable/example/example_0015/README.md) |
<!-- pattern-examples:end -->
