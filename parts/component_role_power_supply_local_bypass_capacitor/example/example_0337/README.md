<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun 9 Do F Sensor Stick

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0337 · 5be4aa

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0008/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_9_dof_sensor_stick_spark_fun_9_do_f_sensor_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0003/README.md) |
| C2 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0003/README.md) |
| C3 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDDIO on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
