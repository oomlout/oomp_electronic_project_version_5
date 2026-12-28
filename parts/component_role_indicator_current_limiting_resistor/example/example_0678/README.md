<!-- atlas-category:start -->
# LED current-limiting resistor · Spectacle Motion Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0678 · cfd3a9

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/README.md) · [Board pattern](../../../board_pattern_servo_controller/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_motion_board_spectacle_motion_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1K | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R5 share Net-(D2-PadA) | [B3](../../../functional_block_indicator_status_power/example/example_0277/README.md) |
| R6 | 1K | 1 → Net-(D3-PadA), 2 → LED | Only D3 and R6 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0864/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
