<!-- atlas-category:start -->
# Reset bias resistor · OSHCamp 2023 Badge

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0037 · 1a3356

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/README.md) · [Board pattern](../../../board_pattern_controller_badge/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_electrolama_oshcamp23_badge_oshcamp23_badge_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 12k 1% | 1 → /RST_C, 2 → VCC | Reset connected to VCC | [B13](../../../functional_block_analog_rail_bias/example/example_0737/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
