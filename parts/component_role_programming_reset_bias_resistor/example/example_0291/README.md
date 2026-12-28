<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Free So C2

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0291 · c8cbe4

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_psoc5/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_free_soc2_spark_fun_free_so_c2_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7K | 1 → !RESET, 2 → 3.3V | Reset connected to 3.3V | [B90](../../../functional_block_programming_reset_bias/example/example_0156/README.md) |
| R2 | 4.7K | 1 → !DEBUG_RESET, 2 → 3.3V | Reset connected to 3.3V | [B91](../../../functional_block_programming_reset_bias/example/example_0157/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
