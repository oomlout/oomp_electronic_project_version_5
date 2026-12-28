<!-- atlas-category:start -->
# LED current-limiting resistor · RP2040 Thing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0128 · 27c9b5

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_rp2040/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_thing_plus_rp2040_rp2040_thing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 1k | 1 → N$17, 2 → V_USB | Only D1 and R2 share N$17 | [B6](../../../functional_block_indicator_activity/example/example_0766/README.md) |
| R8 | 1k | 1 → GND, 2 → N$7 | Only D3 and R8 share N$7 | [B5](../../../functional_block_indicator_status_power/example/example_0184/README.md) |
| R3 | 1k | 1 → GND, 2 → N$1 | Only D4 and R3 share N$1 | [B4](../../../functional_block_indicator_activity/example/example_0765/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
