<!-- pattern-examples:start -->
# XBee Explorer Dongle · example_0005

[board_pattern_radio_xbee](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=cd881f)

[<img src="../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/oomp_normalized/presentation/module_square.svg" width="540" alt="cd881f modules">](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/README.md#inside-the-board)

Source · sparkfun · cd881f · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_xbee_explorer_dongle_xbee_explorer_dongle_current/oomp_normalized/analysis/functional_blocks.yaml)

XBee Explorer Dongle with USB UART bridge and XBee interface.

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB-A](../../../../navigation/functional_block/connector/usb/type_a/README.md) | JP4 · USB-A-H | [B1](../../../functional_block_connector_usb_type_a/example/example_0001/README.md) |
| [Usb filter](../../../../navigation/functional_block/communication/usb_filter/dual_rc/README.md) | R5 · 27 | [B2](../../../functional_block_communication_usb_filter_dual_rc/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft231xs_unresolved/README.md) | U4 · FTS31XS-U<br>Local bypass C11 · Local bypass C14 | [B3](../../../functional_block_communication_usb_uart_ft231xs_unresolved/example/example_0001/README.md) |
| [Radio](../../../../navigation/functional_block/communication/radio/xbee/README.md) | U2 · XBEE-1B3 | [B4](../../../functional_block_communication_radio_xbee/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/mic5219/README.md) | U3 · MIC5219 3.3V<br>Output bypass C1 · Output bypass C2 | [B5](../../../functional_block_power_supply_linear_regulator_3_3_volt_mic5219/example/example_0001/README.md) |
| [Indicators](../../../../navigation/functional_block/indicator/status/xbee/README.md) | D1 · GREEN | [B6](../../../functional_block_indicator_status_xbee/example/example_0001/README.md) |
| [Control links](../../../../navigation/functional_block/communication/handshake/xbee/README.md) | SJ2 · RSSI | [B7](../../../functional_block_communication_handshake_xbee/example/example_0001/README.md) |
| [GPIO header](../../../../navigation/functional_block/connector/gpio/header/2_54_mm/README.md) | JP2 · 11 pads · 2.54 mm | [B8](../../../functional_block_connector_header_xbee/example/example_0006/README.md) |
<!-- pattern-examples:end -->
