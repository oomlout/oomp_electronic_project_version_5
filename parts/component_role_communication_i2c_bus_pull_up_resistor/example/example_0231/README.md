<!-- atlas-category:start -->
# I²C bus pull-up resistor · MAX30105 Breakout

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0231 · 7adc1c

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/README.md) · [Board pattern](../../../board_pattern_sensor_breakout_i2c/example/example_0155/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_max30105_particle_sensor_breakout_max30105_breakout_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R1 | 4.7K | 1 → SDA, 2 → Net-(JP3-Pad3) | Optional via JP3 to 5V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0221/README.md) |
| R2 | 4.7K | 1 → SCL, 2 → Net-(JP3-Pad1) | Optional via JP3 to 5V. Jumper state unknown | [B1](../../../functional_block_communication_i2c_pullups/example/example_0221/README.md) |
| R8 | 4.7K | 1 → LV_SCL, 2 → 1.8V | Direct pull-up to 1.8V | [B3](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0094/README.md) |
| R9 | 4.7K | 1 → LV_SDA, 2 → 1.8V | Direct pull-up to 1.8V | [B2](../../../functional_block_level_translation_mosfet_bus_channel/example/example_0093/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
