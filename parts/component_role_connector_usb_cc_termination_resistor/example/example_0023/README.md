<!-- atlas-category:start -->
# USB-C CC termination resistor · Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Connector circuitry](../../../component_role_connector/README.md) / [USB connection](../../../component_role_connector_usb/README.md) / [USB-C CC termination resistor](../../README.md)

component_role_connector_usb_cc_termination_resistor · example_0023 · 33555c

Biases a configuration channel for connection detection.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![USB-C CC termination resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 5.1K | 1 → CC2, 2 → GND | USB configuration channel connected to GND | [B6](../../../functional_block_analog_rail_bias/example/example_0163/README.md) |
| R8 | 5.1K | 1 → CC1, 2 → GND | USB configuration channel connected to GND | [B7](../../../functional_block_analog_rail_bias/example/example_0164/README.md) |

Trace the individual CC pin and resistor to the appropriate rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
