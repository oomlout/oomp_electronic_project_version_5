<!-- atlas-category:start -->
# Regulating element · Adafruit CAN Bus Feather Wing

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0376 · 772258

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/README.md) · [Board pattern](../../../board_pattern_interface_shield_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_can_bus_feather_wing_pcb_adafruit_can_bus_feather_wing_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP3602 | 1 → 5.0V, 2 → GND, 3 → 3.3V, 4 → Net-(U1-C-), 5 → 3.3V, 6 → Net-(U1-C+) | Primary device in power supply/charge pump | [B2](../../../functional_block_power_supply_charge_pump/example/example_0008/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
