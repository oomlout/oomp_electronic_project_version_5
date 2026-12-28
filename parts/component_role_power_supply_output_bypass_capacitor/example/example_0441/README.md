<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0441 · b49130

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C7 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0023/README.md) |
| C8 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U4 at VOUT on 3.3V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0023/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
