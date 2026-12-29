<!-- atlas-category:start -->
# Local bypass capacitor · Photon IMU Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0014 · 04c8a8

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_photon_imu_shield_photon_imu_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0002/README.md) |
| C2 | 0.1uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDDIO on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0002/README.md) |
| C4 | 10uF | 1 → VDD, 2 → GND | Recorded association with U1 at VDD on VDD | [B2](../../../functional_block_sensor_motion_lsm9ds1/example/example_0002/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
