<!-- atlas-category:start -->
# LED current-limiting resistor · SAMD51 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0542 · a8012a

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_thing_plus/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_samd51_thing_plus_samd51_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 1K | 1 → V_USB, 2 → N$17 | Only D1 and R3 share N$17 | [B5](../../../functional_block_indicator_activity/example/example_0771/README.md) |
| R8 | 330 | 1 → GND, 2 → N$1 | Only D4 and R8 share N$1 | [B4](../../../functional_block_indicator_activity/example/example_0770/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
