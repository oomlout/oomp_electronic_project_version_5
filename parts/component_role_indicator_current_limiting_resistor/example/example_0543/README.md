<!-- atlas-category:start -->
# LED current-limiting resistor · Red VThing Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0543 · a80b4f

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0017/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_red_v_thing_plus_red_vthing_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R13 | 1k | 1 → V_USB, 2 → N$14 | Only D3 and R13 share N$14 | [B8](../../../functional_block_indicator_activity/example/example_0773/README.md) |
| R1 | 4.7k | 1 → SPI_SCK, 2 → N$1 | Only LED1 and R1 share N$1 | [B7](../../../functional_block_indicator_activity/example/example_0772/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
