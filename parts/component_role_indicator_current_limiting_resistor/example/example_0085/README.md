<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Micro Mod GNSS Function Board ZED F9 P

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0085 · 199a35

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/README.md) · [Board pattern](../../../board_pattern_gnss_function_card/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_gnss_function_board_zed_f9_p_spark_fun_micro_mod_gnss_function_board_zed_f9_p_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1k | 1 → Net-(PWRLED0-Pad1), 2 → Net-(D4-PadC) | Only D4 and R6 share Net-(D4-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0406/README.md) |
| R7 | 4.7k | 1 → Net-(R7-Pad1), 2 → Net-(D5-PadC) | Only D5 and R7 share Net-(D5-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0404/README.md) |
| R8 | 4.7k | 1 → Net-(PPSLED0-Pad2), 2 → Net-(D6-PadC) | Only D6 and R8 share Net-(D6-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0405/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
