<!-- pattern-examples:start -->
# CP2102N-Breakout_v10 · example_0025

[board_pattern_interface_usb_uart](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=dc450d)

[<img src="../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="dc450d modules">](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/README.md#inside-the-board)

Source · watterott · dc450d · proposed

[Record](working.yaml) · [Analysis](../../../oomp_project_github_watterott_cp2102_n_breakout_cp2102_n_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · interface · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [USB input](../../../../navigation/functional_block/connector/usb/micro_b/README.md) | USB0 · USB-MICROB-2 | [B1](../../../functional_block_connector_usb_micro_b/example/example_0004/README.md) |
| [CP2102N bridge](../../../../navigation/functional_block/communication/usb_uart/README.md) | IC1 · CP2102N-QFN24<br>Local bypass C4 · Local bypass C5 | [B2](../../../functional_block_communication_usb_uart/example/example_0012/README.md) |
| [DTR and TX translation](../../../../navigation/functional_block/level_translation/mosfet/README.md) | T1 · BSS138PS | [B3](../../../functional_block_level_translation_mosfet/example/example_0011/README.md) |
| [Serial header](../../../../navigation/functional_block/connector/header/power_data/README.md) | FTDI0 · 6 pads · 2.54 mm | [B4](../../../functional_block_connector_header_power_data/example/example_0053/README.md) |
| [RX and TX activity](../../../../navigation/functional_block/indicator/status/README.md) | RX0 · red | [B5](../../../functional_block_indicator_status/example/example_0445/README.md) |
| [Bridge pads](../../../../navigation/functional_block/test/contact/README.md) | CLK0 · PAD-0.5_NC | [B6](../../../functional_block_test_contact/example/example_1283/README.md) |
<!-- pattern-examples:end -->
