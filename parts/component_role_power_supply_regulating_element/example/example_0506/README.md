<!-- atlas-category:start -->
# Regulating element · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0506 · a081ce

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U4 | AP2127K-1.8V | 1 → 3.3V, 2 → GND, 3 → 3.3V, 5 → 1.8V | Primary device in power supply/linear regulator/ap2127 | [B12](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0029/README.md) |
| U5 | 3.3V | 1 → V_USB, 2 → GND, 3 → V_USB, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112k | [B11](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0122/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
