<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MCP2222 Breakout - General Purpose USB to GPIO/SPI/I2C - Stemma QT / Qwiic

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0192 · 33555c

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mcp2222_breakout_pcb_adafruit_mcp2222_breakout_rev_a_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 0.47uF | 1 → VUSB, 2 → GND | Inferred association with IC1 at VUSB on VUSB | [B8](../../../functional_block_communication_usb_bridge_mcp2222/example/example_0001/README.md) |
| C6 | 1uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VDD on VCC | [B8](../../../functional_block_communication_usb_bridge_mcp2222/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
