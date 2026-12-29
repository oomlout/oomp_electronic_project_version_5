<!-- atlas-category:start -->
# Reset bias resistor · AVR Pocket Programmer

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0144 · 65e460

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/README.md) · [Board pattern](../../../board_pattern_programming_avr/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_pocket_avr_programmer_avr_pocket_programmer_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 1K | 1 → RST, 2 → VCC | Reset connected to VCC | [B19](../../../functional_block_programming_reset_bias/example/example_0116/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
