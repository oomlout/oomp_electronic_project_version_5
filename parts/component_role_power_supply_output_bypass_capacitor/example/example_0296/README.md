<!-- atlas-category:start -->
# Output bypass capacitor · Spark Fun IMU Fusion Board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Output bypass capacitor](../../README.md)

component_role_power_supply_output_bypass_capacitor · example_0296 · 7a2636

Supplies short load transients on the output side.

[Board overview](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0012/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_imu_fusion_board_spark_fun_imu_fusion_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Output bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C9 | 10uF | A → VCC, C → GND | Recorded association with U3 at OUT on VCC | [B2](../../../functional_block_power_supply_linear_regulator/example/example_0083/README.md) |

Confirm the regulator output, return and local intent before assigning the role. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
