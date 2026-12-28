<!-- atlas-category:start -->
# Regulating element · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0796 · f86e88

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| IC3 | LM1117 | 1 → N$15, 2 → 5V, 3 → VIN, 4 → 5V | Primary device in power supply/linear regulator/lm1117 | [B4](../../../functional_block_power_supply_linear_regulator_lm1117/example/example_0004/README.md) |
| U2 | AP2127K-1.8V | 1 → 5V, 2 → GND, 3 → CORE_ENABLE, 5 → 1.8V | Primary device in power supply/linear regulator/ap2127 | [B13](../../../functional_block_power_supply_linear_regulator_ap2127/example/example_0035/README.md) |
| U3 | AP2112-3.3V | 1 → 5V, 2 → GND, 3 → 5V, 5 → 3.3V | Primary device in power supply/linear regulator/ap2112 | [B12](../../../functional_block_power_supply_linear_regulator_ap2112/example/example_0054/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
