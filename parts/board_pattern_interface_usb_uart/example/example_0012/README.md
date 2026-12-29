<!-- pattern-examples:start -->
# Adafruit Pi UART USB C · example_0012

[board_pattern_interface_usb_uart](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=0d8397)

[<img src="../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/oomp_normalized/presentation/module_square.svg" width="540" alt="0d8397 modules">](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/README.md#inside-the-board)

Source · adafruit · 0d8397 · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_pi_uart_pcb_adafruit_pi_uart_usb_c_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · uart · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Load switch](../../../../navigation/functional_block/power_supply/load_switch/README.md) | T2 · DMG3415U | [B1](../../../functional_block_power_supply_load_switch/example/example_0001/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 5.1K | [B2](../../../functional_block_configuration_resistor_network/example/example_0016/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | D3 · GREEN | [B3](../../../functional_block_indicator_status_power/example/example_0006/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C1 · 10uF | [B4](../../../functional_block_analog_capacitor/example/example_0024/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 20K · 47K + 1 more | [B5](../../../functional_block_analog_rail_bias/example/example_0031/README.md), [B6](../../../functional_block_analog_rail_bias/example/example_0032/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0033/README.md) |
| [Usb uart](../../../../navigation/functional_block/communication/usb_uart/cp2104/README.md) | U1 · CP2104<br>Local bypass C3 (inferred) | [B8](../../../functional_block_communication_usb_uart_cp2104/example/example_0001/README.md), [B15](../../../functional_block_power_supply_bypass/example/example_0671/README.md) |
| [Raspberry pi](../../../../navigation/functional_block/connector/raspberry_pi/README.md) | U$9 · RASPBERRYPI_2X5 | [B9](../../../functional_block_connector_raspberry_pi/example/example_0001/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X2 · USB_C | [B10](../../../functional_block_connector_usb/example/example_0009/README.md) |
| [Status](../../../../navigation/functional_block/indicator/status/README.md) | RED · YELLOW | [B11](../../../functional_block_indicator_status/example/example_0107/README.md), [B12](../../../functional_block_indicator_status/example/example_0108/README.md) |
| [VBUS rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | 0.1uF · 10uF | [B13](../../../functional_block_power_supply_bypass/example/example_0049/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0239/README.md) |
<!-- pattern-examples:end -->
