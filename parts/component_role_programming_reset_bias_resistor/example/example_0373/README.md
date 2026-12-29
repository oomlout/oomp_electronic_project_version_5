<!-- atlas-category:start -->
# Reset bias resistor · KitTen

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0373 · 18e808

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/README.md) · [Board pattern](../../../board_pattern_mcu_avr/example/example_0063/README.md) · [Source pins and placement](../../../oomp_project_github_freetronics_kit_ten_kit_ten_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R3 | 10K | P$1 → RESET, P$2 → 5V | Reset connected to 5V | [B1](../../../functional_block_controller_avr/example/example_0009/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
