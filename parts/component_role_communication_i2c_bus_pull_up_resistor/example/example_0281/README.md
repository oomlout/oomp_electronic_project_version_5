<!-- atlas-category:start -->
# I²C bus pull-up resistor · LSM303 breakout board

[Navigation](../../../../navigation/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0281 · 94bd53

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/README.md) · [Board pattern](../../../board_pattern_sensor_magnetic_compass/example/example_0004/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_lsm303_breakout_lsm303_breakout_board_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7k | 1 → SCL_M, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0101/README.md) |
| R2 | 4.7k | 1 → SDA_M, 2 → 1.8V | Direct pull-up to 1.8V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0102/README.md) |
| R3 | 4.7k | 1 → SCL, 2 → VCC | Direct pull-up to VCC | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0101/README.md) |
| R4 | 4.7k | 1 → SDA, 2 → VCC | Direct pull-up to VCC | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0102/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
