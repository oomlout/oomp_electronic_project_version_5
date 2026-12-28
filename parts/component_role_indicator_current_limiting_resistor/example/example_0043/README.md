<!-- atlas-category:start -->
# LED current-limiting resistor · ESP32 Thing Plus UFL

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0043 · 0fbcce

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_wireless/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_esp32_thing_plus_u_fl_esp32_thing_plus_ufl_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → V_USB, 2 → N$17 | Only D1 and R3 share N$17 | [B3](../../../functional_block_indicator_activity/example/example_0842/README.md) |
| R4 | 1k | 1 → 13, 2 → N$2 | Only D3 and R4 share N$2 | [B2](../../../functional_block_indicator_activity/example/example_0841/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
