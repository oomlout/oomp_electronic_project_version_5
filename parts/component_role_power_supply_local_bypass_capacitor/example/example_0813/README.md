<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit MCP2221

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0813 · e2fd1b

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_bridge/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_mcp2221_pcb_adafruit_mcp2221_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 1uF | 1 → VCC, 2 → GND | Inferred association with IC1 at VDD on VCC | [B6](../../../functional_block_communication_usb_bridge_mcp2221/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
