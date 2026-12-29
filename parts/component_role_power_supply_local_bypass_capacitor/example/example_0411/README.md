<!-- atlas-category:start -->
# Local bypass capacitor · ESP32 GPS Motion Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Supply and bypass](../../../component_role_power_supply/README.md) / [Local bypass capacitor](../../README.md)

component_role_power_supply_local_bypass_capacitor · example_0411 · 713a8d

Stores charge near an IC supply pin. Proximity suggests an association but cannot prove design intent.

[Board overview](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Local bypass capacitor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| C4 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDDIO on 3.3V | [B3](../../../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md) |
| C5 | 0.1uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B3](../../../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md) |
| C8 | 10uF | 1 → 3.3V, 2 → GND | Recorded association with U1 at VDD on 3.3V | [B3](../../../functional_block_sensor_motion_lsm9ds1/example/example_0004/README.md) |

Check the original circuit and mechanical drawing before reusing this example. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
