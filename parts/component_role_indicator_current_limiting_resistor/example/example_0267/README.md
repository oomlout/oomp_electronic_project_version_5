<!-- atlas-category:start -->
# LED current-limiting resistor · Battery Block

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0267 · 544594

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_edison_battery_block_battery_block_current/README.md) · [Board pattern](../../../board_pattern_power_battery_charger/example/example_0010/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_edison_battery_block_battery_block_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 330 | 1 → Net-(D1-PadA), 2 → VIN | Only D1 and R2 share Net-(D1-PadA) | [B3](../../../functional_block_indicator_activity/example/example_0553/README.md) |
| R3 | 1k | 1 → Net-(D2-PadC), 2 → GND | Only D2 and R3 share Net-(D2-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0552/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
