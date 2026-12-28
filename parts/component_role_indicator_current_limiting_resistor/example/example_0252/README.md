<!-- atlas-category:start -->
# LED current-limiting resistor · Geiger Counter

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0252 · 510018

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/README.md) · [Board pattern](../../../board_pattern_radiation_counter/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_geiger_counter_geiger_counter_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 330 | 1 → N$19, 2 → 5V | Only LED1 and R12 share N$19 | [B6](../../../functional_block_indicator_status_power/example/example_0219/README.md) |
| R13 | 330 | 1 → N$20, 2 → N$21 | Only LED2 and R13 share N$20 | [B5](../../../functional_block_indicator_activity/example/example_0535/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
