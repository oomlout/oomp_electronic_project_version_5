<!-- atlas-category:start -->
# Regulating element · CH549 type C Power Delivery

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0601 · bd018a

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_ch55xduino_ch549_type_c_power_delivery_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_usb_c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_ch55xduino_ch549_type_c_power_delivery_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MCP1703CB | 1 → GND, 2 → +5V, 3 → VUSB | Primary device in power supply/linear regulator/mcp1703 | [B5](../../../functional_block_power_supply_linear_regulator_mcp1703/example/example_0002/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
