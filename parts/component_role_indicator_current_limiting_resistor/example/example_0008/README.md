<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Micro Mod Function Board Blues Notecarrier

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0008 · 02d549

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_cellular_function_board_blues_wireless_notecarrier_spark_fun_micro_mod_function_board_blues_notecarrier_current/README.md) · [Board pattern](../../../board_pattern_carrier_notecard/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_cellular_function_board_blues_wireless_notecarrier_spark_fun_micro_mod_function_board_blues_notecarrier_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 1k | 1 → Net-(R1-Pad1), 2 → Net-(D1-PadC) | Only D1 and R1 share Net-(D1-PadC) | [B3](../../../functional_block_indicator_status_power/example/example_0155/README.md) |
| R2 | 1k | 1 → Net-(PWR_LED0-Pad2), 2 → Net-(D2-PadC) | Only D2 and R2 share Net-(D2-PadC) | [B4](../../../functional_block_indicator_status_power/example/example_0156/README.md) |
| R6 | 2.2k | 1 → Net-(AUX_EN_LED0-Pad2), 2 → Net-(D3-PadC) | Only D3 and R6 share Net-(D3-PadC) | [B2](../../../functional_block_indicator_activity/example/example_0359/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
