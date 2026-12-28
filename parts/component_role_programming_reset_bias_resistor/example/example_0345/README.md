<!-- atlas-category:start -->
# Reset bias resistor · Micro Mod Lo Ra 1 W Function Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0345 · f350ea

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_micro_mod_function_lo_ra_1_w_micro_mod_lo_ra_1_w_function_board_current/README.md) · [Board pattern](../../../board_pattern_radio_spi/example/example_0007/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_micro_mod_function_lo_ra_1_w_micro_mod_lo_ra_1_w_function_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R16 | 100k | 1 → LORA_~{RST}, 2 → 3.3V | Reset connected to 3.3V | [B4](../../../functional_block_analog_rail_bias/example/example_2057/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
