<!-- atlas-category:start -->
# LED current-limiting resistor · Spark Fun Main Board Single

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Indication](../../../component_role_indicator/README.md) / [LED current-limiting resistor](../../README.md)

component_role_indicator_current_limiting_resistor · example_0348 · 6fc0aa

Limits current flowing through an LED.

[Board overview](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/README.md) · [Board pattern](../../../board_pattern_carrier_micromod/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spark_fun_micro_mod_main_board_single_spark_fun_main_board_single_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![LED current-limiting resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R17 | 1k | 1 → Net-(D2-PadA), 2 → 3.3V_QWIIC | Only D2 and R17 share Net-(D2-PadA) | [B5](../../../functional_block_indicator_status_power/example/example_0188/README.md) |
| R11 | 1k | 1 → Net-(D3-PadA), 2 → 3.3V | Only D3 and R11 share Net-(D3-PadA) | [B6](../../../functional_block_indicator_status_power/example/example_0355/README.md) |
| R5 | 4.7k | 1 → VIN, 2 → Net-(D4-PadA) | Only D4 and R5 share Net-(D4-PadA) | [B8](../../../functional_block_indicator_activity/example/example_0444/README.md) |
| R8 | 2.2k | 1 → Net-(D8-PadA), 2 → VIN | Only D8 and R8 share Net-(D8-PadA) | [B7](../../../functional_block_indicator_status_power/example/example_0189/README.md) |

Show that the LED current flows through this resistor. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
