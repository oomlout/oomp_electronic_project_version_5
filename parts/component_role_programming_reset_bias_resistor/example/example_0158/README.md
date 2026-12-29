<!-- atlas-category:start -->
# Reset bias resistor · Red Bot

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0158 · 6b5ee6

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/README.md) · [Board pattern](../../../board_pattern_controller_robotics/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_bot_with_optical_encoder_red_bot_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → 5V, 2 → RESET | Reset connected to 5V | [B46](../../../functional_block_programming_reset_bias/example/example_0120/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
