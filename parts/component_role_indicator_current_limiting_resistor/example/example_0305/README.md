<!-- atlas-category:start -->
# LED current-limiting resistor · Gator Log

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0305 · 5f6f15

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_gator_log_gator_log_current/README.md) · [Board pattern](../../../board_pattern_data_logger_serial/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gator_log_gator_log_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → Net-(U1-PD5(T1)), 2 → Net-(D1-PadA) | Only D1 and R1 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0574/README.md) |
| R6 | 330 | 1 → SCK, 2 → Net-(D3-PadA) | Only D3 and R6 share Net-(D3-PadA) | [B4](../../../functional_block_indicator_activity/example/example_0575/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
