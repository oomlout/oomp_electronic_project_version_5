<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Mega Pro Mini 3.3 V

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0203 · 4f49e0

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_mega_pro_mini_spark_fun_mega_pro_mini_3_3_v_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C6 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0065/README.md) |
| C8 | 10uF | A → 3.3V, C → GND | Recorded association with U2 at OUT on 3.3V | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0065/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
