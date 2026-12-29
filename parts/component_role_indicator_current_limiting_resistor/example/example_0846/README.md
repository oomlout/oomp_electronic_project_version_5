<!-- atlas-category:start -->
# LED current-limiting resistor · mini-motor-controller

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0846 · 8e0110

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/README.md) · [Board pattern](../../../board_pattern_drive_stepper/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_jana_marie_mini_motor_controller_mini_motor_controller_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 5k1 | 1 → GND, 2 → Net-(D1-K) | Only D1 and R5 share Net-(D1-K) | [B8](../../../functional_block_indicator_status/example/example_0440/README.md) |
| R6 | 5k1 | 1 → GND, 2 → Net-(D2-K) | Only D2 and R6 share Net-(D2-K) | [B8](../../../functional_block_indicator_status/example/example_0440/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
