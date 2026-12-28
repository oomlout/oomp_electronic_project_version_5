<!-- atlas-category:start -->
# Reset bias resistor · Purpletooth Jamboree

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0040 · 1ea811

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/README.md) · [Board pattern](../../../board_pattern_audio_bluetooth/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_purpletooth_jamboree_purpletooth_jamboree_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10K | 1 → !RESET, 2 → 3.3V | Reset connected to 3.3V | [B90](../../../functional_block_programming_reset_bias/example/example_0091/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
