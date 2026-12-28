<!-- atlas-category:start -->
# Regulating element · Machine Learning MM Carrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0637 · c7b93c

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_machine_learning_carrier_machine_learning_mm_carrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | AP2127K-1.8V | 1 → 3.3V, 2 → GND, 3 → PWM1/CAM_VDD, 5 → 1.8V | Primary device in power supply/linear regulator/ap2127 | [B7](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0033/README.md) |
| U5 | AP7361C-33FGE | 1 → VREG_3.3V, 4 → GND, 5 → N$12, 8 → VIN, EP → GND | Primary device in power supply/linear regulator | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0106/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
