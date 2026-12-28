<!-- atlas-category:start -->
# Reset bias resistor · ATmega128 RFA1 Dev Board

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0035 · 1832cb

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_atmega128_rfa1_dev_atmega128_rfa1_dev_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 10k | 1 → RESET, 2 → 3.3V | Reset connected to 3.3V | [B40](../../../functional_block_programming_reset_bias/example/example_0086/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
