<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Gyro Breakout L3 G4200 D

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0835 · e8b4db

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_angular_velocity/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tri_axis_gyro_breakout_l3_g4200_d_spark_fun_gyro_breakout_l3_g4200_d_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VCC, 2 → GND | Inferred association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_motion_l3g4200d/example/example_0001/README.md) |
| C2 | 10uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_motion_l3g4200d/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
