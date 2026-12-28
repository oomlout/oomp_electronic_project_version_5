<!-- atlas-category:start -->
# I²C bus pull-up resistor · Red Board Plus

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0223 · 789ec8

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_arduino/example/example_0011/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_red_board_plus_red_board_plus_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 2.2k | 1 → LV_SCL, 2 → 3.3V | Direct pull-up to 3.3V | [B6](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0089/README.md) |
| R5 | 2.2k | 1 → LV_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B7](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0090/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
