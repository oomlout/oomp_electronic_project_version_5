<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Micro Mod Function SARA R5

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0160 · 336550

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/README.md) · [Board pattern](../../../board_pattern_radio_cellular/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_lte_gnss_function_board_u_blox_sara_r5_spark_fun_micro_mod_function_sara_r5_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R43 | 240 | 1 → Net-(LTE_RI_LED0-Pad1), 2 → Net-(D16-PadC) | Only D16 and R43 share Net-(D16-PadC) | [B4](../../../functional_block_indicator_activity/example/example_0464/README.md) |
| R46 | 100 | 1 → LTE_~{ON}, 2 → Net-(D17-PadC) | Only D17 and R46 share Net-(D17-PadC) | [B5](../../../functional_block_indicator_activity/example/example_0465/README.md) |
| R49 | 2.2k | 1 → LTE_~{NI}, 2 → Net-(D18-PadC) | Only D18 and R49 share Net-(D18-PadC) | [B3](../../../functional_block_indicator_activity/example/example_0463/README.md) |
| R4 | 4.7k | 1 → Net-(R4-Pad1), 2 → Net-(D3-PadC) | Only D3 and R4 share Net-(D3-PadC) | [B6](../../../functional_block_indicator_status_power/example/example_0195/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
