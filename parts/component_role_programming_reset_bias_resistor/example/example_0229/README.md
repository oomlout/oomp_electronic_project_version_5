<!-- atlas-category:start -->
# Reset bias resistor · Qwiic Joystick

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0229 · a3d564

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/README.md) · [Board pattern](../../../board_pattern_input_joystick_i2c/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_joystick_qwiic_joystick_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10k | 1 → 3.3V, 2 → ~{RST} | Reset connected to 3.3V | [B8](../../../functional_block_programming_reset_bias/example/example_0142/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
