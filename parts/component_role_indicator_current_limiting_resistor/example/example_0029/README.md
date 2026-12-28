<!-- atlas-category:start -->
# LED current-limiting resistor · Pi Servo p HAT

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0029 · 0a0dcc

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/README.md) · [Board pattern](../../../board_pattern_driver_servo/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pi_servo_hat_pi_servo_p_hat_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 330 | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R12 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0368/README.md) |
| R16 | 1k | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R16 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0369/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
