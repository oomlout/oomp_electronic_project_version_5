<!-- atlas-category:start -->
# Regulating element · Adafruit Fruit Jam

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0102 · 1eab69

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/README.md) · [Board pattern](../../../board_pattern_controller_computer/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_fruit_jam_pcb_adafruit_fruit_jam_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | AP2112K-3.3 | 1 → 5.0V, 2 → GND, 3 → 5.0V, 5 → 3.3V | Primary device in power supply/linear regulator | [B12](../../../functional_block_power_supply_linear_regulator/example/example_0005/README.md) |
| U5 | AP2127K-1.8 | 1 → 5.0V, 2 → GND, 3 → 5.0V, 5 → 1.8V | Primary device in power supply/linear regulator/ap2127 | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
