<!-- atlas-category:start -->
# Regulating element · sparkfun photon redboard

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0821 · fe0019

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wifi/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_red_board_sparkfun_photon_redboard_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | V_REG_LM1117SOT223 | 1 → Net-(U2-ADJ), 2 → 3.3V, 3 → VIN, 4 → 3.3V | Primary device in power supply/linear regulator/lm1117 | [B2](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0005/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
