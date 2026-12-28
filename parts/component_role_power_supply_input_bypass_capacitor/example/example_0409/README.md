<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun OpenScale - IoT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0409 · b49130

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_load_cell/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_open_scale_io_t_spark_fun_open_scale_bt_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C17 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U4 at VIN on 5V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0023/README.md) |
| C18 | 10uF | 1 → 5V, 2 → GND | Recorded association with U4 at VIN on 5V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0023/README.md) |
| C6 | 0.1uF | 1 → 5V, 2 → GND | Recorded association with U4 at VIN on 5V | [B11](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0023/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
