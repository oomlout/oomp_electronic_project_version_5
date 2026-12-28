<!-- atlas-category:start -->
# I²C bus pull-up resistor · tsunami

[Atlas](../../../../navigation/atlas/README.md) / [Component role](../../../component_role/README.md) / [Bus configuration](../../../component_role_communication/README.md) / [I²C configuration](../../../component_role_communication_i2c/README.md) / [I²C bus pull-up resistor](../../README.md)

component_role_communication_i2c_bus_pull_up_resistor · example_0190 · 66fd32

Returns an open-drain bus line to its high state.

[Board overview](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/README.md) · [Board pattern](../../../board_pattern_audio_player/example/example_0002/README.md) · [Source pins and placement](../../../oomp_project_github_sparkfun_tsunami_tsunami_current/oomp_normalized/analysis/functional_blocks.yaml) · [Compare examples](../README.md)

The sketch illustrates the general role. The table records this particular circuit.

[![I²C bus pull-up resistor principle](summary.svg)](summary.svg)

| Reference | Value or footprint | Pin → net | Evidence | Circuit |
|---|---|---|---|---|
| R14 | 4.7K | 1 → I2C_SDA, 2 → 3.3V | Direct pull-up to 3.3V | [B3](../../../functional_block_communication_i2c_pullups/example/example_0331/README.md) |

Verify SDA or SCL and trace any enable jumper to the correct rail. These are CAD observations. Verify compatibility and fitted options separately.
<!-- atlas-category:end -->
