<!-- atlas-category:start -->
# Reset bias resistor · RG Medium Matrix

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0341 · f1478a

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/README.md) · [Board pattern](../../../board_pattern_display_driver_led_matrix/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_led_matrix_serial_interface_red_green_rg_medium_matrix_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10K | 1 → RST, 2 → VCC | Reset connected to VCC | [B18](../../../functional_block_programming_reset_bias/example/example_0170/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
