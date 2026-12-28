<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic GPS RTK2 ublox ZED-F9P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0346 · 6f2213

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_breakout/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_gps_rtk2_qwiic_gps_rtk2_ublox_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 1k | 1 → Net-(D1-PadA), 2 → Net-(PPS_LED0-Pad1) | Only D1 and R11 share Net-(D1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0607/README.md) |
| R12 | 1k | 1 → Net-(D3-PadA), 2 → Net-(R12-Pad2) | Only D3 and R12 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0679/README.md) |
| R13 | 1k | 1 → Net-(D4-PadA), 2 → Net-(FENCE0-Pad1) | Only D4 and R13 share Net-(D4-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0678/README.md) |
| R1 | 1k | 1 → Net-(LED2-PadA), 2 → Net-(PWR0-Pad1) | Only LED2 and R1 share Net-(LED2-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0362/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
