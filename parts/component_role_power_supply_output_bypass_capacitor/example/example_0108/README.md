<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun ZED F9 R u FL

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0108 · 2b6580

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/README.md) · [Board pattern](../../../board_pattern_gnss_dead_reckoning/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_gps_dead_reckoning_zed_f9_r_spark_fun_zed_f9_r_u_fl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C10 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0094/README.md) |
| C12 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0094/README.md) |
| C2 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0094/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U5 at OUT on 3.3V | [B13](../../../functional_block_power_supply_linear_regulator_ap2112k/example/example_0094/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
