<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Pro Micro

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0221 · 9e3c8c

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pro_micro_v20_spark_fun_pro_micro_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → RESET, 2 → VCC | Reset connected to VCC | [B3](../../../functional_block_programming_reset/example/example_0181/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
