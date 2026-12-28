<!-- atlas-category:start -->
# Reset bias resistor · Adafruit 2.13in e Ink Bonnet

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0097 · 480f35

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_adafruit_adafruit_2_13in_e_ink_bonnet_pcb_adafruit_2_13in_e_ink_bonnet_current/README.md) · [Board pattern](../../../board_pattern_display_shield_spi/example/example_0005/README.md) · [Source pins and placement](../../../oomp_project_github_adafruit_adafruit_2_13in_e_ink_bonnet_pcb_adafruit_2_13in_e_ink_bonnet_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R6 | 100K | 1 → RESET, 2 → 3.3V | Reset connected to 3.3V | [B13](../../../functional_block_programming_reset_bias/example/example_0022/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
