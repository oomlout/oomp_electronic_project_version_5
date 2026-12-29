<!-- atlas-category:start -->
# Regulating element · Adafruit Pi Cowbell CAN Bus

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0208 · 411239

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pi_cowbell_can_bus_pcb_adafruit_pi_cowbell_can_bus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | AP3602 | 1 → 5.0V, 2 → GND, 3 → 3.3V, 4 → Net-(U1-C-), 5 → 3.3V, 6 → Net-(U1-C+) | Primary device in power supply/charge pump | [B3](../../../functional_block_power_supply_charge_pump/example/example_0004/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
