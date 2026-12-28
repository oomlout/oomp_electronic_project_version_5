<!-- atlas-category:start -->
# Regulating element · Tapestry

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0768 · f1cf7e

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/README.md) · [Board pattern](../../../board_pattern_audio/example/example_0049/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tapestry_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U3 | LM1117 | 1 → N$25, 2 → 3.3V_A, 3 → N$9, 4 → 3.3V_A | Primary device in power supply/linear regulator/lm1117 | [B3](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0002/README.md) |
| U4 | LM1117 | 1 → N$29, 2 → 3.3V, 3 → N$9, 4 → 3.3V | Primary device in power supply/linear regulator/lm1117 | [B4](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0003/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
