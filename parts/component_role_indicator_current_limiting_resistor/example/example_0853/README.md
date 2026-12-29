<!-- atlas-category:start -->
# LED current-limiting resistor · CANdiy-FD-Shield_v11

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0853 · 809c12

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/README.md) · [Board pattern](../../../board_pattern_interface_can/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_watterott_candiy_shield_candiy_fd_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 1k | 1 → 7, 2 → Net-(D2-PadA) | Only D2 and R5 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_status/example/example_0444/README.md) |
| R4 | 1k | 1 → 8, 2 → Net-(D3-PadA) | Only D3 and R4 share Net-(D3-PadA) | [B5](../../../functional_block_indicator_status/example/example_0444/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
