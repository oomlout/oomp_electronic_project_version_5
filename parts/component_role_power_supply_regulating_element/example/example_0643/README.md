<!-- atlas-category:start -->
# Regulating element · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Regulating element](../../README.md)

component_role_power_supply_regulating_element · example_0643 · c8cbe4

Maintains the output rail as the load changes.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Regulating element principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| U2 | MIC5219 5V | 1 → V_IN, 2 → GND, 3 → V_IN, 4 → N$2, 5 → 5V | Primary device in power supply/linear regulator/mic5219 | [B7](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0011/README.md) |
| U3 | MIC5219 3.3V | 1 → V_IN, 2 → GND, 3 → V_IN, 5 → 3.3V | Primary device in power supply/linear regulator/mic5219 | [B6](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0010/README.md) |

Identify input, output, control or reference connections and verify the device function. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
