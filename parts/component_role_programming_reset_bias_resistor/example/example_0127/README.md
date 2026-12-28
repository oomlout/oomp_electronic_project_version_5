<!-- atlas-category:start -->
# Reset bias resistor · Serial LCD Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0127 · 5abc24

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/README.md) · [Board pattern](../../../board_pattern_display_breakout_uart/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_serial_lcd_kit_serial_lcd_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | P$1 → RESET, P$2 → 5V | Reset connected to 5V | [B2](../../../functional_block_programming_reset/example/example_0149/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
