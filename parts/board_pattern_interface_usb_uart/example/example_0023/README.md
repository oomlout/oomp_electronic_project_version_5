<!-- pattern-examples:start -->
# Serial Basic CH340G · example_0023

[board_pattern_interface_usb_uart](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dac161)

[<img src="../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/oomp_normalized/presentation/module_square.svg" width="540" alt="dac161 modules">](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/README.md#inside-the-board)

Source · sparkfun · dac161 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_g_serial_basic_current/oomp_normalized/analysis/functional_blocks.yaml)

B1 Micro-B, B2 CH340G and B3 UART header.

Original format and interface labels · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Micro-B](../../../../navigation/functional_block/connector/usb/micro_b/README.md) | J1 · microB | [B1](../../../functional_block_connector_usb_micro_b/example/example_0001/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340g/README.md) | U2 · CH340G<br>Local bypass C3 | [B2](../../../functional_block_communication_usb_uart_ch340g/example/example_0001/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J2 · 6 pads · 2.54 mm | [B3](../../../functional_block_connector_header_uart_six/example/example_0002/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U1 · AP2112-3.3V<br>Input bypass C1 · Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0003/README.md) |
| [Rail selector](../../../../navigation/functional_block/power_supply/rail_selector/three_pad/paste/README.md) | JP1 · JUMPER-PAD-3-2OF3_NC_BY_PASTE | [B5](../../../functional_block_power_supply_rail_selector_three_pad_paste/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/dual/buffered_rx/README.md) | D1 · GREEN | [B6](../../../functional_block_indicator_activity_dual_buffered_rx/example/example_0001/README.md) |
| [Crystal](../../../../navigation/functional_block/clock/crystal/12_mhz/README.md) | Y2 · 12MHz | [B7](../../../functional_block_clock_crystal_12_mhz/example/example_0001/README.md) |
<!-- pattern-examples:end -->
