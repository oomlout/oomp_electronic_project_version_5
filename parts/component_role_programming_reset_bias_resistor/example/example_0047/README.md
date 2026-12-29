<!-- atlas-category:start -->
# Reset bias resistor · PCA9546 Breakout

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0047 · 222e28

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_breakout_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_pca9546_pcb_pca9546_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 10K | 1 → RESET, 2 → VCC | Reset connected to VCC | [B15](../../../functional_block_programming_reset_bias/example/example_0012/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
