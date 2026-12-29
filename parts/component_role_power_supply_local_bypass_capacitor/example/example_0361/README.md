<!-- atlas-category:start -->
# Local bypass capacitor · Spark Fun lsm9ds0 breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0361 · 63b72e

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lsm9_ds0_breakout_spark_fun_lsm9ds0_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0009/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm9_ds0_breakout_spark_fun_lsm9ds0_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 10uF | A → VCC, C → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_motion_lsm9ds0/example/example_0001/README.md) |
| C4 | 1.0uF | 1 → VCC, 2 → GND | Recorded association with U1 at VDD on VCC | [B2](../../../functional_block_sensor_motion_lsm9ds0/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
