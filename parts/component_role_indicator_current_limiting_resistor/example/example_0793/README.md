<!-- atlas-category:start -->
# LED current-limiting resistor · sparkfun nrf52832 breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0793 · f552a2

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_bluetooth/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_n_rf52832_breakout_sparkfun_nrf52832_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → Net-(JP6-Pad2), 2 → Net-(D1-PadC) | Only D1 and R2 share Net-(D1-PadC) | [B5](../../../functional_block_indicator_status_power/example/example_0358/README.md) |
| R1 | 1k | 1 → Net-(D2-PadA), 2 → VDD | Only D2 and R1 share Net-(D2-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0945/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
