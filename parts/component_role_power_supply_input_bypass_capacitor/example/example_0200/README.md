<!-- atlas-category:start -->
# Input bypass capacitor · Spark Fun GPS Evaluation Board GP 2106

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0200 · 55b93e

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/README.md) · [Board pattern](../../../board_pattern_gnss_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_evaluation_board_gp_2106_spark_fun_gps_evaluation_board_gp_2106_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U2 at IN on VCC | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0068/README.md) |
| C4 | 10uF | A → VCC, C → GND | Recorded association with U2 at IN on VCC | [B6](../../../functional_block_power_supply_linear_regulator/example/example_0068/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
