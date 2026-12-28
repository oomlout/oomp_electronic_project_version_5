<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun Main Board Single

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0256 · 6fc0aa

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C2 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U4 at IN on VCC | [B9](../../../functional_block_power_supply_linear_regulator/example/example_0050/README.md) |
| C5 | 0.1uF | 1 → VCC_MEAS, 2 → GND | Recorded association with U5 at IN on VCC_MEAS | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0081/README.md) |
| C8 | 10uF | 1 → VCC_MEAS, 2 → GND | Recorded association with U5 at IN on VCC_MEAS | [B10](../../../functional_block_power_supply_linear_regulator/example/example_0081/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
