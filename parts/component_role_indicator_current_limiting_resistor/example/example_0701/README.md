<!-- atlas-category:start -->
# LED current-limiting resistor · BC127 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0701 · d7be83

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_bluetooth/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_bc127_breakout_board_bc127_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 240 | 1 → N$7, 2 → 3.3V | Only D1 and R2 share N$7 | [B5](../../../functional_block_indicator_activity/example/example_0880/README.md) |
| R4 | 240 | 1 → N$6, 2 → 3.3V | Only D2 and R4 share N$6 | [B6](../../../functional_block_indicator_activity/example/example_0881/README.md) |
| R3 | 240 | 1 → N$2, 2 → 3.3V | Only D3 and R3 share N$2 | [B4](../../../functional_block_indicator_activity/example/example_0879/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
