<!-- atlas-category:start -->
# I²C bus pull-up resistor · Qduino Mini

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0469 · fa74d4

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/README.md) · [Board pattern](../../../board_pattern_mcu_breakout_avr/example/example_0033/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_qduino_mini_sfe_qduino_mini_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R11 | 4.7K | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B5](../../../functional_block_communication_i2c_pullups/example/example_0239/README.md) |
| R12 | 4.7K | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B5](../../../functional_block_communication_i2c_pullups/example/example_0239/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
