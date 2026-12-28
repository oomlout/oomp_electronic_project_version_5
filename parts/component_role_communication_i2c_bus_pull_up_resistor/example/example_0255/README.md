<!-- atlas-category:start -->
# I²C bus pull-up resistor · Touch Shield

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0255 · 897d5d

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_touch_shield_touch_shield_current/README.md) · [Board pattern](../../../board_pattern_touch_shield_i2c/example/example_0003/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_touch_shield_touch_shield_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R2 | 10k | 1 → SDA_H, 2 → 5V | Direct pull-up to 5V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0095/README.md) |
| R3 | 10k | 1 → SDA_L, 2 → 3.3V | Direct pull-up to 3.3V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0095/README.md) |
| R4 | 10k | 1 → SCL_H, 2 → 5V | Direct pull-up to 5V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0096/README.md) |
| R5 | 10k | 1 → SCL_L, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0096/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
