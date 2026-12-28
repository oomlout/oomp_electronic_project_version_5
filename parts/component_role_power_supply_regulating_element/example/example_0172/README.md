<!-- atlas-category:start -->
# Regulating element · Bus Piratea

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0172 · 347e59

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/README.md) · [Board pattern](../../../board_pattern_interface_bus_adapter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bus_pirate_bus_piratea_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | MIC5205 3V3 | 1 → 5V, 2 → GND, 3 → 5V, 5 → VCC | Primary device in power supply/linear regulator/mic5205 | [B5](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0002/README.md) |
| U2 | MIC5205 3V3 | 1 → 5V, 2 → GND, 3 → VREGEN, 5 → SW3V3 | Primary device in power supply/linear regulator/mic5205 | [B6](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0003/README.md) |
| U4 | MIC5205 5V0 | 1 → 5V, 2 → GND, 3 → VREGEN, 5 → SW5V0 | Primary device in power supply/linear regulator/mic5205 | [B7](../../../functional_block_power_supply_linear_regulator_mic5205/example/example_0004/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
