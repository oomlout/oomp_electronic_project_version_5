<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun Gyro Breakout LPY503 AL

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0245 · 42e4be

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_angular_velocity/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gyro_breakout_lpy503_al_spark_fun_gyro_breakout_lpy503_al_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B4](../../../functional_block_sensor_motion_lpy5xxx/example/example_0001/README.md) |
| C4 | 10uF | A → 3.3V, C → GND | Recorded association with U1 at VDD on 3.3V | [B4](../../../functional_block_sensor_motion_lpy5xxx/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
