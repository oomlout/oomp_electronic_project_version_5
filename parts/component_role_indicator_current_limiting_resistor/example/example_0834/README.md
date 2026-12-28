<!-- atlas-category:start -->
# LED current-limiting resistor · Base Block

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0834 · ff5855

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/README.md) · [Board pattern](../../../board_pattern_interface_usb_uart/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_base_block_base_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → Net-(R3-Pad1), 2 → Net-(D1-PadC) | Only D1 and R3 share Net-(D1-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0995/README.md) |
| R4 | 1K | 1 → Net-(R4-Pad1), 2 → Net-(D2-PadC) | Only D2 and R4 share Net-(D2-PadC) | [B6](../../../functional_block_indicator_activity/example/example_0996/README.md) |
| R5 | 1K | 1 → Net-(R5-Pad1), 2 → Net-(D3-PadC) | Only D3 and R5 share Net-(D3-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0994/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
