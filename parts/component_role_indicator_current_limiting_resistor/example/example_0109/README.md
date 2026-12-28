<!-- atlas-category:start -->
# LED current-limiting resistor · Wireless Motor Driver Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0109 · 2315f0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/README.md) · [Board pattern](../../../board_pattern_driver_motor_shield/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_wireless_motor_driver_shield_wireless_motor_driver_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1k | 1 → FUSED_3.3V, 2 → Net-(D1-PadA) | Only D1 and R6 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0425/README.md) |
| R7 | 1k | 1 → FUSED_3.3V, 2 → Net-(D2-PadA) | Only D2 and R7 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0422/README.md) |
| R8 | 1k | 1 → Net-(D3-PadA), 2 → RSSI | Only D3 and R8 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0424/README.md) |
| R1 | 1k | 1 → Net-(D4-PadC), 2 → AOUT1 | Only D4 and R1 share Net-(D4-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0420/README.md) |
| R2 | 1k | 1 → Net-(D5-PadA), 2 → AOUT1 | Only D5 and R2 share Net-(D5-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0426/README.md) |
| R3 | 1k | 1 → Net-(D6-PadC), 2 → BOUT1 | Only D6 and R3 share Net-(D6-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0421/README.md) |
| R4 | 1k | 1 → Net-(D7-PadA), 2 → BOUT1 | Only D7 and R4 share Net-(D7-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0427/README.md) |
| R5 | 330 | 1 → GND, 2 → Net-(D8-PadC) | Only D8 and R5 share Net-(D8-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0423/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
