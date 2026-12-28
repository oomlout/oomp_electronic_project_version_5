<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Micro Mod DA16200 Function

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0039 · 1c50ce

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/README.md) · [Board pattern](../../../board_pattern_radio_wifi/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_da16200_function_spark_fun_micro_mod_da16200_function_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R5 | 4.7k | 1 → FACTORY_RESET, 2 → 3.3V | Reset connected to 3.3V | [B28](../../../functional_block_programming_reset_bias/example/example_0090/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
