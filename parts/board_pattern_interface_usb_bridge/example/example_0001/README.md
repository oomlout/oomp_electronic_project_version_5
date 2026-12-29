<!-- pattern-examples:start -->
# Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic · example_0001

[board_pattern_interface_usb_bridge](../../README.md) · [Compare examples](../README.md) · [Project](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md#inside-the-board) · [Interactive square](https://oomlout.github.io/oomp_electronic_project_version_5/functional_blocks/squares/?board=33555c)

[<img src="../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/presentation/module_square.svg" width="540" alt="33555c modules">](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md#inside-the-board)

Source · adafruit · 33555c · complete

[Record](working.yaml) · [Analysis](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml)

Original format and interface labels · usb

## Inside this example

Select a block number to see its numbered circuit example and source references.

| Function | Implementation | Blocks |
|---|---|---|
| [Voltage sense](../../../../navigation/functional_block/power_supply/voltage_sense/README.md) | R4 · 20K | [B1](../../../functional_block_power_supply_voltage_sense/example/example_0001/README.md) |
| [I²C · JST SH](../../../../navigation/functional_block/connector/i2c/jst/sh/1_mm/README.md) | CONN1 · 4 pads · 1 mm | [B2](../../../functional_block_connector_i2c_stemma_qt/example/example_0045/README.md) |
| [Resistor network](../../../../navigation/functional_block/configuration/resistor_network/README.md) | R9 · 10K | [B3](../../../functional_block_configuration_resistor_network/example/example_0066/README.md) |
| [Indicator](../../../../navigation/functional_block/indicator/status/power/README.md) | LED1 · green | [B4](../../../functional_block_indicator_status_power/example/example_0024/README.md) |
| [Linear regulator](../../../../navigation/functional_block/power_supply/linear_regulator/ap2112/README.md) | U2 · AP2112-3.3<br>Input bypass C1 · Output bypass C10 | [B5](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0007/README.md) |
| [Rail bias](../../../../navigation/functional_block/analog/rail_bias/README.md) | 2 × 5.1K | [B6](../../../functional_block_analog_rail_bias/example/example_0163/README.md), [B7](../../../functional_block_analog_rail_bias/example/example_0164/README.md) |
| [Usb bridge](../../../../navigation/functional_block/communication/usb_bridge/mcp2222/README.md) | IC1 · MCP2222-I/REB<br>Local bypass C2 (inferred) · Local bypass C6 (inferred) | [B8](../../../functional_block_communication_usb_bridge_mcp2222/example/example_0001/README.md), [B13](../../../functional_block_power_supply_bypass/example/example_0266/README.md), [B14](../../../functional_block_power_supply_bypass/example/example_0734/README.md) |
| [Data only header](../../../../navigation/functional_block/connector/data/header/2_54_mm/README.md) | JP1 · 9 pads · 2.54 mm | [B9](../../../functional_block_connector_header/example/example_0295/README.md) |
| [USB](../../../../navigation/functional_block/connector/usb/README.md) | X6 · USBC | [B10](../../../functional_block_connector_usb/example/example_0131/README.md) |
| [Switch](../../../../navigation/functional_block/input/switch/README.md) | SW1 · MS-22C01-G010 | [B11](../../../functional_block_input_switch/example/example_0108/README.md) |
| [+3V3 rail bypass](../../../../navigation/functional_block/power_supply/bypass/README.md) | C9 · 0.1uF | [B12](../../../functional_block_power_supply_bypass/example/example_0483/README.md) |
| [Test contacts](../../../../navigation/functional_block/test/contact/README.md) | 2 × TPTP17R | [B15](../../../functional_block_test_contact/example/example_0310/README.md), [B16](../../../functional_block_test_contact/example/example_0311/README.md) |
<!-- pattern-examples:end -->
