<!-- atlas-category:start -->
# Input bypass capacitor · SparkFun 9DoF IMU Breakout - IM19

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Input bypass capacitor](../../README.md)

component_role_power_supply_input_bypass_capacitor · example_0473 · d213b9

Provides local charge at the supply input.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Input bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C8 | 10uF | 1 → 5V, 2 → GND | Recorded association with U3 at VIN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C9 | 1.0uF | 1 → 5V, 2 → GND | Recorded association with U3 at VIN on 5V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |

Confirm the input rail, return, placement and circuit context. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
