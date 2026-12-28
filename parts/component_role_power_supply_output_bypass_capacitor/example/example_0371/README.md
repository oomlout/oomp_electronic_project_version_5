<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0371 · 9b1a52

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0019/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C13 | 10uF | A → VCC, C → GND | Recorded association with U2 at OUT on VCC | [B6](../../../functional_block_power_supply_linear_regulator_mic5219/example/example_0013/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
