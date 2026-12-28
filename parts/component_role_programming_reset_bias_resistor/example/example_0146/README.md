<!-- atlas-category:start -->
# Reset bias resistor · tsunami

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0146 · 66fd32

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 100k | 1 → NRESET, 2 → 3.3V | Reset connected to 3.3V | [B134](../../../functional_block_programming_reset_bias/example/example_0171/README.md) |
| R3 | 10K | 1 → NRESET, 2 → 3.3V | Reset connected to 3.3V | [B135](../../../functional_block_programming_reset_bias/example/example_0172/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
