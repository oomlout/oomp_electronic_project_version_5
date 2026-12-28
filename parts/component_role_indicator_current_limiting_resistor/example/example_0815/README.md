<!-- atlas-category:start -->
# LED current-limiting resistor · Dual Port Logging Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0815 · fb2b56

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/README.md) · [Board pattern](../../../board_pattern_shield_data_logger/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_thing_plus_dual_port_logging_shield_dual_port_logging_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 1k | 1 → Net-(D1-PadA), 2 → VCC | Only D1 and R8 share Net-(D1-PadA) | [B4](../../../functional_block_indicator_status_power/example/example_0366/README.md) |
| R17 | 1k | 1 → Net-(D2-PadA), 2 → ACTIVITY | Only D2 and R17 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_activity/example/example_0960/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
