<!-- atlas-category:start -->
# Local bypass capacitor · LSM6 DS3 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0390 · 6b6528

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_six_axis/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm6_ds3_breakout_lsm6_ds3_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C3 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U2 at VDD on VDD | [B2](../../../functional_block_sensor_motion_lsm6ds3/example/example_0003/README.md) |
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U2 at VDDIO on 3.3V | [B2](../../../functional_block_sensor_motion_lsm6ds3/example/example_0003/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
