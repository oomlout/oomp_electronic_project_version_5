<!-- atlas-category:start -->
# Reset bias resistor · Spectacle Director Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0245 · ac050a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/README.md) · [Board pattern](../../../board_pattern_controller_audio/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_spectacle_director_board_spectacle_director_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R10 | 10k | 1 → ~{RESET}, 2 → 3.3V | Reset connected to 3.3V | [B5](../../../functional_block_programming_reset/example/example_0185/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
