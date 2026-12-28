<!-- atlas-category:start -->
# LED current-limiting resistor · Qwiic Solid State Relay

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0796 · f5e937

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/README.md) · [Board pattern](../../../board_pattern_relay_controller_i2c/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_quad_solid_state_relay_qwiic_solid_state_relay_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → Net-(D1-PadA), 2 → 3.3V | Only D1 and R1 share Net-(D1-PadA) | [B7](../../../functional_block_indicator_activity/example/example_0946/README.md) |
| R11 | 1k | 1 → Net-(D11-PadC), 2 → Net-(PWR0-Pad2) | Only D11 and R11 share Net-(D11-PadC) | [B11](../../../functional_block_indicator_status_power/example/example_0173/README.md) |
| R4 | 1k | 1 → Net-(D2-PadA), 2 → 3.3V | Only D2 and R4 share Net-(D2-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0948/README.md) |
| R7 | 1k | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R7 share Net-(D3-PadA) | [B9](../../../functional_block_indicator_activity/example/example_0949/README.md) |
| R10 | 1k | 1 → Net-(D4-PadA), 2 → 3.3V | Only D4 and R10 share Net-(D4-PadA) | [B10](../../../functional_block_indicator_activity/example/example_0947/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
