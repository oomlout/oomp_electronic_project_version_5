<!-- atlas-category:start -->
# Regulating element · Adafruit Qualia Driver

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0799 · f8eb08

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_qualia_driver_pcb_adafruit_qualia_driver_current/README.md) · [Board pattern](../../../board_pattern_display_displayport/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_qualia_driver_pcb_adafruit_qualia_driver_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MCP16321T-330E/NG  | 1 → Net-(L2-1), 2 → VIN, 3 → VIN, 4 → GND, 5 → Net-(L2-2), 10 → Net-(U2-BOOST), 11 → VIN, 12 → Net-(L2-1), 13 → Net-(L2-1), 14 → GND, 15 → GND, 16 → Net-(L2-1), THERMAL → GND | Primary device in power supply/switching converter/mcp16321 | [B1](../../../functional_block_power_supply_switching_converter_mcp16321/example/example_0001/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
