<!-- atlas-category:start -->
# Output bypass capacitor · SparkFun 9DoF IMU Breakout - IM19

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0507 · d213b9

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_im19_imu_breakout_spark_fun_im19_imu_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C10 | 1.0uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C12 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C2 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U3 at VOUT on 3.3V | [B4](../../../functional_block_power_supply_linear_regulator_rt9080/example/example_0032/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
