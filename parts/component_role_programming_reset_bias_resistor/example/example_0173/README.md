<!-- atlas-category:start -->
# Reset bias resistor · Simon Says PTH

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0173 · 7658cb

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_simon_says_simon_says_pth_current/README.md) · [Board pattern](../../../board_pattern_input_game/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_simon_says_simon_says_pth_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | P$1 → RESET, P$2 → 3.3V | Reset connected to 3.3V | [B3](../../../functional_block_programming_reset_dtr/example/example_0004/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
