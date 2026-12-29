<!-- atlas-category:start -->
# LED current-limiting resistor · Red Bot

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0342 · 6b5ee6

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1k | 1 → Net-(D3-PadC), 2 → RXLED | Only D3 and R5 share Net-(D3-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0596/README.md) |
| R7 | 1k | 1 → Net-(D4-PadA), 2 → SCK | Only D4 and R7 share Net-(D4-PadA) | [B2](../../../functional_block_indicator_activity/example/example_0597/README.md) |
| R6 | 1k | 1 → Net-(D5-PadC), 2 → TXLED | Only D5 and R6 share Net-(D5-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0598/README.md) |
| R8 | 1k | 1 → Net-(D6-PadA), 2 → 5V | Only D6 and R8 share Net-(D6-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0247/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
