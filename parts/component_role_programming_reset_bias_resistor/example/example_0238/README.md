<!-- atlas-category:start -->
# Reset bias resistor · RGB Matrix

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0238 · a89e9f

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current/README.md) · [Board pattern](../../../board_pattern_lighting_matrix/example/example_0006/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_rgb_rgb_matrix_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RST, 2 → VCC | Reset connected to VCC | [B11](../../../functional_block_analog_rail_bias/example/example_1470/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
