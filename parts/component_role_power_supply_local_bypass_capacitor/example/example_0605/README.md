<!-- atlas-category:start -->
# Local bypass capacitor · LSM9DS1TR IMU

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0605 · a7b7f4

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0015/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_accelerometer_gyroscope_magnetometer_lsm9_ds1_tr_breakout_hardware_design_sensor_imu_lsm9ds1tr_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C1 | 100n | 1 → GND, 2 → 3V3 | Recorded association with U2 at VDDIO on 3V3 | [B6](../../../functional_block_sensor_motion_lsm9ds1tr/example/example_0001/README.md) |
| C3 | 10u | 1 → 3V3, 2 → GND | Recorded association with U2 at VDD on 3V3 | [B6](../../../functional_block_sensor_motion_lsm9ds1tr/example/example_0001/README.md) |
| C5 | 100n | 1 → GND, 2 → 3V3 | Recorded association with U2 at VDDIO on 3V3 | [B6](../../../functional_block_sensor_motion_lsm9ds1tr/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
