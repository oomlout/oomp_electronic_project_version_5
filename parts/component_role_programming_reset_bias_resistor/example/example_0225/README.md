<!-- atlas-category:start -->
# Reset bias resistor · Artemis Dev Kit

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Reset and programming](../../../component_role_programming/README.md) / [Reset bias resistor](../../README.md)

component_role_programming_reset_bias_resistor · example_0225 · a081ce

Sets the reset line's resting voltage.

[Board overview](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_artemis/example/example_0001/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_artemis_dev_kit_artemis_dev_kit_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![Reset bias resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R12 | 10k | 1 → !RST!_BTN, 2 → 3.3V | Reset connected to 3.3V | [B19](../../../functional_block_analog_rail_bias/example/example_1645/README.md) |
| R19 | 5.62k | 1 → !INTFC_RST, 2 → V_USB | Reset connected to V_USB | [B24](../../../functional_block_analog_resistor/example/example_0997/README.md) |
| R20 | 10k | 1 → !INTFC_RST, 2 → GND | Reset connected to GND | [B21](../../../functional_block_analog_rail_bias/example/example_1647/README.md) |

Verify a direct path from the reset pin through the resistor to supply or ground. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
