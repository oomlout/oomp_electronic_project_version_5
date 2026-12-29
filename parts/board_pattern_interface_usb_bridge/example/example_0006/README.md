<!-- pattern-examples:start -->
# Adafruit MCP2221 · example_0006

[board_pattern_interface_usb_bridge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=e2fd1b)

[<img src="../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/oomp_normalized/presentation/module_square.svg" width="540" alt="e2fd1b modules">](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/README.md#inside-the-board)

Source · adafruit · e2fd1b · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B1](../../../functional_block_connector_i2c_stemma_qt/example/example_0189/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R1 · 5.1K | [B2](../../../functional_block_configuration_resistor_network/example/example_0276/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · green | [B3](../../../functional_block_indicator_status_power/example/example_0124/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Input bypass C1 · Output bypass C10 · Output bypass C9 | [B4](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0045/README.md) |
| [Capacitor](../../../../navigation/functional_block/analog/capacitor/README.md) | C2 · 1uF | [B5](../../../functional_block_analog_capacitor/example/example_0511/README.md) |
| [Usb bridge](../../../../navigation/functional_block/communication/usb_bridge/mcp2221/README.md) | IC1 · MCP2221_ML<br>Local bypass C6 (inferred) | [B6](../../../functional_block_communication_usb_bridge_mcp2221/example/example_0001/README.md), [B10](../../../functional_block_power_supply_bypass/example/example_0734/README.md) |
| [Strap](../../../../navigation/functional_block/configuration/strap/README.md) | SJ1 · SOLDERJUMPER_2WAY | [B7](../../../functional_block_configuration_strap/example/example_0363/README.md) |
| [UART header](../../../../navigation/functional_block/connector/uart/header/2_54_mm/README.md) | JP1 · 6 pads · 2.54 mm | [B8](../../../functional_block_connector_header/example/example_1131/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USBC | [B9](../../../functional_block_connector_usb/example/example_0131/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPTP17R | [B11](../../../functional_block_test_contact/example/example_0310/README.md), [B12](../../../functional_block_test_contact/example/example_0311/README.md) |
<!-- pattern-examples:end -->
