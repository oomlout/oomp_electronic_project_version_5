<!-- atlas-category:start -->
# Reset bias resistor · 32 U4 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0207 · 90c707

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0018/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_32_u4_breakout_board_32_u4_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RST, 2 → VCC | Reset connected to VCC | [B2](../../../functional_block_programming_reset/example/example_0174/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
