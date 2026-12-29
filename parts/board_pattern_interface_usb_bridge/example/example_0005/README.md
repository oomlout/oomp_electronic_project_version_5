<!-- pattern-examples:start -->
# Adafruit CH9328 UART to HID Keyboard Breakout · example_0005

[board_pattern_interface_usb_bridge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=db5d71)

[<img src="../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/presentation/module_square.svg" width="540" alt="db5d71 modules">](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/README.md#inside-the-board)

Source · adafruit · db5d71 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_ch9328_breakout_pcb_adafruit_ch9328_uart_to_hid_keyboard_breakout_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Mode](../../../../navigation/functional_block/configuration/mode/README.md) | SW2 · DIPSW 4P 1.27mm | [B1](../../../functional_block_configuration_mode/example/example_0036/README.md) |
| [Activity](../../../../navigation/functional_block/indicator/activity/README.md) | RED · YELLOW | [B2](../../../functional_block_indicator_activity/example/example_0302/README.md), [B3](../../../functional_block_indicator_activity/example/example_0303/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C3 · 220pF | [B4](../../../functional_block_analog_capacitor/example/example_0483/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K | [B5](../../../functional_block_analog_rail_bias/example/example_0545/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0546/README.md) |
| [Usb hid](../../../../navigation/functional_block/communication/usb_hid/ch9328/README.md) | IC2 · CH9328_SKINNY<br>Local bypass C1 (inferred) | [B7](../../../functional_block_communication_usb_hid_ch9328/example/example_0001/README.md), [B12](../../../functional_block_power_supply_bypass/example/example_0769/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_2WAY | [B8](../../../functional_block_configuration_strap/example/example_0351/README.md) |
| [Power and data header](../../../../navigation/functional_block/connector/power_and_data/header/2_54_mm/README.md) | JP1 · 4 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_1105/README.md) |
| [Power and data · JST SH](../../../../navigation/functional_block/connector/power_and_data/jst/sh/1_mm/README.md) | X1 · 3 pads · 1 mm | [B10](../../../functional_block_connector_uart/example/example_0006/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USBC | [B11](../../../functional_block_connector_usb/example/example_0153/README.md) |
| [VCC rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C4 · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0680/README.md) |
| [3.3V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C2 · 1uF | [B14](../../../functional_block_power_supply_bypass/example/example_0752/README.md) |
| [+5V rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C6 · 1uF | [B15](../../../functional_block_power_supply_bypass/example/example_0003/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 4 × TESTPOINTROUND1.5MMNO · 2 × TPTP17R | [B16](../../../functional_block_test_contact/example/example_0353/README.md), [B17](../../../functional_block_test_contact/example/example_0354/README.md), [B18](../../../functional_block_test_contact/example/example_0355/README.md), [B19](../../../functional_block_test_contact/example/example_0356/README.md), [B20](../../../functional_block_test_contact/example/example_0310/README.md), [B21](../../../functional_block_test_contact/example/example_0311/README.md) |
<!-- pattern-examples:end -->
