<!-- atlas-category:start -->
# Reset bias resistor · Qwiic Mux

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0087 · 40c8f9

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/README.md) · [Board pattern](../../../board_pattern_interface_i2c_multiplexer/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qwiic_mux_tca9548_a_qwiic_mux_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R22 | 10k | 1 → ~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B37](../../../functional_block_programming_reset_bias/example/example_0095/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
