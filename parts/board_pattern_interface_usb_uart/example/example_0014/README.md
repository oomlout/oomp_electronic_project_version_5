<!-- pattern-examples:start -->
# FTDI Smart Basic · example_0014

[board_pattern_interface_usb_uart](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=40d394)

[<img src="../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/presentation/module_square.svg" width="540" alt="40d394 modules">](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/README.md#inside-the-board)

Source · sparkfun · 40d394 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_ftdi_smart_basic_ftdi_smart_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Uart](../../../../navigation/functional_block/communication/uart/switch/README.md) | U3 · TS3USB221A<br>Local bypass C6 (inferred) | [B1](../../../functional_block_communication_uart_switch/example/example_0002/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_1169/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | 2 × GREEN · RED | [B2](../../../functional_block_indicator_activity/example/example_0500/README.md), [B3](../../../functional_block_indicator_activity/example/example_0501/README.md), [B4](../../../functional_block_indicator_activity/example/example_0502/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/mic5219/README.md) | U2 · MIC5219 3.3V<br>Input bypass C1 · Input bypass C2 · Output bypass C3 · Output bypass C5 | [B5](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0004/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C4 · 0.1uF | [B6](../../../functional_block_analog_capacitor/example/example_1004/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ft232/README.md) | U1 · FT232RLSSOP | [B7](../../../functional_block_communication_usb_uart_ft232/example/example_0006/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE | [B8](../../../functional_block_configuration_strap/example/example_0624/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP2 · 2 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1716/README.md) |
| [Uart](../../../../navigation/functional_block/connector/uart/README.md) | FTDI_BASICPTH · FTDI_DEVICE | [B10](../../../functional_block_connector_uart/example/example_0012/README.md), [B11](../../../functional_block_connector_uart/example/example_0013/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | JP4 · USB Micro B | [B12](../../../functional_block_connector_usb/example/example_0237/README.md) |
<!-- pattern-examples:end -->
