<!-- atlas-category:start -->
# Reset bias resistor · Spark Fun Red Stick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0296 · cdf6ac

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0026/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_stick_spark_fun_red_stick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | 1 → RESET, 2 → VCC | Reset connected to VCC | [B4](../../../functional_block_programming_reset/example/example_0201/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
