<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun Micro Mod Function SARA R5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0126 · 336550

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C28 | 4.7uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0053/README.md) |
| C30 | 0.22uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0053/README.md) |
| C32 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B7](../../../functional_block_power_supply_linear_regulator/example/example_0053/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
