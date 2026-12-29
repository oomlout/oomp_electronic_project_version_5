<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic Quad Relay

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0213 · 449dd6

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/README.md) · [Board pattern](../../../board_pattern_drive_relay/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_quad_relay_qwiic_quad_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 1k | 1 → Net-(D11-PadC), 2 → Net-(LED0-Pad2) | Only D11 and R11 share Net-(D11-PadC) | [B8](../../../functional_block_indicator_status_power/example/example_0206/README.md) |
| R11 | 1k | 1 → Net-(D11-PadC), 2 → Net-(LED0-Pad2) | Only LED0 and R11 share Net-(LED0-Pad2) | [B8](../../../functional_block_indicator_status_power/example/example_0206/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
