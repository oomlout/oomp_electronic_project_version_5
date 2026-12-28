<!-- atlas-category:start -->
# LED current-limiting resistor · GPS Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0605 · b7e900

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/README.md) · [Board pattern](../../../board_pattern_gps_shield_uart/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_gps_shield_gps_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1K | 1 → Net-(D1-PadA), 2 → Net-(R1-Pad2) | Only D1 and R1 share Net-(D1-PadA) | [B2](../../../functional_block_indicator_status_power/example/example_0312/README.md) |
| R4 | 330 | 1 → GND, 2 → Net-(D2-PadC) | Only D2 and R4 share Net-(D2-PadC) | [B1](../../../functional_block_indicator_activity/example/example_0813/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
