<!-- atlas-category:start -->
# Reset bias resistor · Micro ATX

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0312 · db9253

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/README.md) · [Board pattern](../../../board_pattern_unclassified_pcb_only/example/example_0031/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_stupid_arduinos_micro_atx_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10KOHM-0603-1_10W-1% | 1 → 5V, 2 → /RESET | Reset connected to 5V | [B25](../../../functional_block_programming_reset_bias/example/example_0165/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
