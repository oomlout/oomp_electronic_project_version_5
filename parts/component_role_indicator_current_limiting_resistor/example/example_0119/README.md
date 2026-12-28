<!-- atlas-category:start -->
# LED current-limiting resistor · CAP1203

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0119 · 25b6d0

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/README.md) · [Board pattern](../../../board_pattern_input_touch/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_capacitive_touch_slider_cap1203_cap1203_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → 3.3V, 2 → Net-(D2-PadA) | Only D2 and R3 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0301/README.md) |
| R1 | 1k | 1 → Net-(D3-PadA), 2 → Net-(JP2-Pad1) | Only D3 and R1 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0431/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
