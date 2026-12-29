<!-- pattern-examples:start -->
# Serial Basic CH340C · example_0021

[board_pattern_interface_usb_uart](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=d44969)

[<img src="../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="d44969 modules">](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/README.md#inside-the-board)

Source · sparkfun · d44969 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_sparkfun_serial_basic_breakout_ch340_c_serial_basic_ch340_c_current/oomp_normalized/analysis/functional_blocks.yaml)

B1 USB-C, B2 CH340C and B3 UART header.

Original format and interface labels · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB-C](../../../../navigation/functional_block/connector/usb/type_c/dual_rd/README.md) | J2 | [B1](../../../functional_block_connector_usb_type_c_dual_rd/example/example_0002/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/ch340c/README.md) | U5 · CH340C | [B2](../../../functional_block_communication_usb_uart_ch340c/example/example_0001/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | J1 · 6 pads · 2.54 mm | [B3](../../../functional_block_connector_header_uart_six/example/example_0003/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/3_3_volt/ap2112k/README.md) | U1 · 3.3V<br>Input bypass C1 · Output bypass C2 | [B4](../../../functional_block_power_supply_linear_regulator_3_3_volt_ap2112k/example/example_0003/README.md) |
| [Rail selector](../../../../navigation/functional_block/power_supply/rail_selector/three_pad/trace/README.md) | JP1 · JUMPER-SMT_3_1-NC_TRACE_SILK | [B5](../../../functional_block_power_supply_rail_selector_three_pad_trace/example/example_0001/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/dual/direct/README.md) | LED2 · Yellow | [B6](../../../functional_block_indicator_activity_dual_direct/example/example_0001/README.md) |
<!-- pattern-examples:end -->
