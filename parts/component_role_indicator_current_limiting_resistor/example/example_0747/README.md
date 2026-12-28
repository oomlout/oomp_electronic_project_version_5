<!-- atlas-category:start -->
# LED current-limiting resistor · XBEE3 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0747 · e4681c

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_xbee/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_xbee3_thing_plus_xbee3_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1k | 1 → V_USB, 2 → Net-(D1-PadA) | Only D1 and R3 share Net-(D1-PadA) | [B6](../../../functional_block_indicator_activity/example/example_0914/README.md) |
| R4 | 1k | 1 → D4, 2 → Net-(D3-PadA) | Only D3 and R4 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0913/README.md) |
| R9 | 1k | 1 → 3.3V, 2 → Net-(D4-PadA) | Only D4 and R9 share Net-(D4-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0301/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
