<!-- atlas-category:start -->
# Local bypass capacitor · Adafruit LIS3MDL + LSM6DS33

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0067 · 12d373

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_lsm6_ds33_lis3_mdl_pcb_adafruit_lis3_mdl_lsm6_ds33_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C5 | 1uF | 1 → 3.3V, 2 → GND | Recorded association with IC1 at VDD on 3.3V | [B3](../../../functional_block_sensor_motion_magnetometer_lis3mdl/example/example_0001/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
