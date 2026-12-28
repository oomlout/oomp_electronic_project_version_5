<!-- atlas-category:start -->
# Reset bias resistor · Red Five

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0358 · f86e88

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_red_v_red_five_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout/example/example_0020/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_v_red_five_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R20 | 100k | 1 → DBG_RESET, 2 → 3.3V | Reset connected to 3.3V | [B2](../../../functional_block_programming_debug_controller/example/example_0003/README.md) |
| R6 | 100k | 1 → !RESET, 2 → 3.3V | Reset connected to 3.3V | [B56](../../../functional_block_programming_reset_bias/example/example_0169/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
