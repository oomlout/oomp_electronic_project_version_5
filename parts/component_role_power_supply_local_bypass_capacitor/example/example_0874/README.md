<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun 6 Do F LSM6 DSO

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0874 · f4b591

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_qwiic_6_do_f_lsm6_dso_spark_fun_6_do_f_lsm6_dso_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B4](../../../functional_block_sensor_motion_lsm6ds0/example/example_0001/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDIO on 3.3V | [B4](../../../functional_block_sensor_motion_lsm6ds0/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
