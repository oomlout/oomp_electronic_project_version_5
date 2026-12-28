<!-- atlas-category:start -->
# Reset bias resistor · Qduino Mini

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0363 · fa74d4

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R8 | 10K | 1 → !RST, 2 → VCC | Reset connected to VCC | [B27](../../../functional_block_programming_reset_bias/example/example_0177/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
