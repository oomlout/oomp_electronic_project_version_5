<!-- atlas-category:start -->
# Reset bias resistor · Christmas Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0251 · afccff

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_through_hole_christmas_kit_christmas_kit_current/README.md) · [Board pattern](../../../board_pattern_lighting_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_through_hole_christmas_kit_christmas_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | P$1 → RESET, P$2 → VCC | Reset connected to VCC | [B8](../../../functional_block_programming_reset_bias/example/example_0145/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
