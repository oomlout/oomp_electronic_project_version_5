<!-- pattern-examples:start -->
# Adafruit Power Boost 500 C · example_0022

[board_pattern_power_battery_charger](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=ab4e62)

[<img src="../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="ab4e62 modules">](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/README.md#inside-the-board)

Source · adafruit · ab4e62 · partial

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_power_boost_500_charger_pcb_adafruit_power_boost_500_c_current/oomp_normalized/analysis/functional_blocks.yaml)

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Switching converter](../../../../navigation/functional_block/power_supply/switching_converter/boost/tps61090/README.md) | U1 · TPS61090RSAR<br>Local bypass C1 · Local bypass C4 · Output bypass C2 · Output bypass C5 | [B1](../../../functional_block_power_supply_switching_converter_boost_tps61090/example/example_0002/README.md) |
| [Feedback](../../../../navigation/functional_block/power_supply/feedback/divider/README.md) | R3 · 1.87Mohm | [B2](../../../functional_block_power_supply_feedback_divider/example/example_0007/README.md) |
| [Voltage sense](../../../../navigation/functional_block/battery/voltage_sense/README.md) | R1 · 1.87Mohm | [B3](../../../functional_block_battery_voltage_sense/example/example_0007/README.md) |
| [Low battery](../../../../navigation/functional_block/indicator/status/low_battery/README.md) | Q1 · MMUN2133LT1G | [B4](../../../functional_block_indicator_status_low_battery/example/example_0003/README.md) |
| [USB](../../../../navigation/functional_block/communication/usb/data_bias/README.md) | R11 · 75K 1% | [B5](../../../functional_block_communication_usb_data_bias/example/example_0004/README.md) |
| [Charger](../../../../navigation/functional_block/battery/charger/mcp73831/README.md) | U2 · MCP73831T-2ACI/OT<br>Local bypass C6 | [B6](../../../functional_block_battery_charger_mcp73831/example/example_0024/README.md) |
| [Charge status](../../../../navigation/functional_block/indicator/status/charge/README.md) | LED3 · ORANGE | [B7](../../../functional_block_indicator_status_charge/example/example_0010/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | PWR0 · BLUE | [B8](../../../functional_block_indicator_status_power/example/example_0091/README.md) |
| [Charge program](../../../../navigation/functional_block/battery/charge_program/README.md) | R8 · 2k | [B9](../../../functional_block_battery_charge_program/example/example_0012/README.md) |
| [Power · JST PH](../../../../navigation/functional_block/connector/power/jst/ph/2_mm/README.md) | B1 · 2 pads · 2 mm | [B10](../../../functional_block_connector_battery/example/example_0027/README.md) |
| [Power header](../../../../navigation/functional_block/connector/power/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B11](../../../functional_block_connector_header/example/example_0863/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B12](../../../functional_block_connector_header/example/example_0864/README.md) |
| [Terminal](../../../../navigation/functional_block/connector/terminal/README.md) | X1 · TERMBLOCK_1X2 | [B13](../../../functional_block_connector_terminal/example/example_0101/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | USBA_FEMALE · microUSB | [B14](../../../functional_block_connector_usb/example/example_0124/README.md), [B15](../../../functional_block_connector_usb/example/example_0125/README.md) |
| [Enable](../../../../navigation/functional_block/power_supply/enable/README.md) | R13 · 340K | [B16](../../../functional_block_power_supply_enable/example/example_0013/README.md) |
<!-- pattern-examples:end -->
