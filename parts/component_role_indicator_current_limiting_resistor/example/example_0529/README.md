<!-- atlas-category:start -->
# LED current-limiting resistor · L86-M33 GNSS easyC

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0529 · a40f06

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/README.md) · [Board pattern](../../../board_pattern_gnss_receiver_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_soldered_electronics_gnss_gps_l86_m33_breakout_with_easy_c_hardware_design_sensor_gnss_l86m33_easyc_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 2k2 | 1 → Net-(JP2-Pad2), 2 → Net-(D3-A) | Only D3 and R9 share Net-(D3-A) | [B5](../../../functional_block_indicator_status_power/example/example_0148/README.md) |
| R10 | 2k2 | 1 → Net-(JP4-Pad2), 2 → Net-(D4-A) | Only D4 and R10 share Net-(D4-A) | [B4](../../../functional_block_indicator_activity/example/example_0352/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
