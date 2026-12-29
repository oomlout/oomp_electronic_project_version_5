<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Tri Axis Accel Breakout LIS331

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0827 · e5d0f9

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_lis331_spark_fun_tri_axis_accel_breakout_lis331_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_acceleration/example/example_0030/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_triple_axis_accelerometer_breakout_lis331_spark_fun_tri_axis_accel_breakout_lis331_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 10uF | A → VCC, C → GND | Recorded association with U1 at VDD on VCC | [B1](../../../functional_block_sensor_motion_lis331/example/example_0001/README.md) |
| C2 | 0.1uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B1](../../../functional_block_sensor_motion_lis331/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
