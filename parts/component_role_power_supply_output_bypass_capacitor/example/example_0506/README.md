<!-- atlas-category:start -->
# Output bypass capacitor · DA16200 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0506 · d1a3bf

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_da16200_da16200_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0010/README.md) |
| C9 | 2.2uF | 1 → 3.3V, 2 → GND | Recorded association with U7 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator_xc6222/example/example_0010/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
