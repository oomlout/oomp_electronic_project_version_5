<!-- atlas-category:start -->
# LED current-limiting resistor · ESP32 GPS Motion Shield

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0355 · 713a8d

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/README.md) · [Board pattern](../../../board_pattern_sensor_motion_imu_nine_axis/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_motion_shield_esp32_gps_motion_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 470 | 1 → Net-(D1-PadA), 2 → GPS_LED | Only D1 and R1 share Net-(D1-PadA) | [B1](../../../functional_block_indicator_activity/example/example_0613/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
