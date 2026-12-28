<!-- atlas-category:start -->
# Regulating element · RN41 Rootooth

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0742 · e63b88

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_roo_tooth_rn41_rootooth_current/README.md) · [Board pattern](../../../board_pattern_radio_uart/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_roo_tooth_rn41_rootooth_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U1 | V_REG_317SMD | 1 → Net-(U1-ADJ), 2 → 5V, 3 → 15V | Primary device in power supply/linear regulator | [B1](../../../functional_block_power_supply_linear_regulator/example/example_0118/README.md) |
| U3 | V_REG_LDOSMD | 1 → 5V, 2 → GND, 3 → 5V, 5 → VCC | Primary device in power supply/linear regulator | [B4](../../../functional_block_power_supply_linear_regulator/example/example_0119/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
