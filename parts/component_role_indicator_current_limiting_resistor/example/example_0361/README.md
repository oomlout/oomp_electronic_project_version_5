<!-- atlas-category:start -->
# LED current-limiting resistor · sparkfun battery babysitter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0361 · 72d352

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/README.md) · [Board pattern](../../../board_pattern_battery_charger_gauge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_battery_babysitter_sparkfun_battery_babysitter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R9 | 180 | 1 → Net-(D1-PadC), 2 → ~{CHG} | Only D1 and R9 share Net-(D1-PadC) | [B10](../../../functional_block_indicator_status_charge/example/example_0018/README.md) |
| R10 | 1K | 1 → Net-(D2-PadC), 2 → Net-(R10-Pad2) | Only D2 and R10 share Net-(D2-PadC) | [B11](../../../functional_block_indicator_status_power_good/example/example_0006/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
